import json
from collections.abc import AsyncIterator, Generator, Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

pytest.importorskip("pydantic_ai")

from pydantic_ai import ModelHTTPError, ModelResponse, ToolCallPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from pydantic_ai.models.test import TestModel

from app.ai.agent import MAX_REQUESTS, ai_agent
from app.api.deps import get_current_user, get_db
from app.api.routes import ai
from app.models import Item, User


@pytest.fixture
def client() -> Iterator[TestClient]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        user = User(
            email="alice@example.com",
            hashed_password="not-a-real-hash",
            full_name="Alice",
        )
        session.add(user)
        session.commit()
        session.refresh(user)
        session.add(Item(title="Alice item", owner_id=user.id))
        session.commit()

        def override_get_db() -> Generator[Session]:
            yield session

        test_app = FastAPI()
        test_app.include_router(ai.router, prefix="/api/v1")
        test_app.dependency_overrides[get_db] = override_get_db
        test_app.dependency_overrides[get_current_user] = lambda: user

        with TestClient(test_app) as test_client:
            yield test_client
    engine.dispose()


def test_chat_returns_typed_output(client: TestClient) -> None:
    model = TestModel(
        custom_output_args={"answer": "Two items", "used_tool": "list_my_items"}
    )
    with ai_agent.override(model=model):
        response = client.post("/api/v1/ai/chat", json={"message": "My items?"})

    assert response.status_code == 200
    assert response.json() == {
        "answer": "Two items",
        "used_tool": "list_my_items",
    }


def test_chat_stream_returns_server_sent_events(client: TestClient) -> None:
    model = TestModel(custom_output_text="hello stream")
    with ai_agent.override(model=model):
        response = client.post("/api/v1/ai/chat/stream", json={"message": "Hello"})

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    events = [
        line.removeprefix("data: ")
        for line in response.text.splitlines()
        if line.startswith("data: ")
    ]
    text = "".join(json.loads(event) for event in events if event != "[DONE]")
    assert text == "hello stream"
    assert events[-1] == "[DONE]"


def _failing_model() -> FunctionModel:
    def fail(_messages: list[object], _info: AgentInfo) -> ModelResponse:
        raise ModelHTTPError(status_code=500, model_name="test", body="secret detail")

    async def fail_stream(
        _messages: list[object], _info: AgentInfo
    ) -> AsyncIterator[str]:
        raise ModelHTTPError(status_code=500, model_name="test", body="secret detail")
        yield ""

    return FunctionModel(fail, stream_function=fail_stream)


def _events(body: str) -> list[tuple[str, str]]:
    """Parse server-sent events into (event name, data) pairs."""
    events = []
    for block in body.strip().split("\n\n"):
        fields = dict(line.split(": ", 1) for line in block.splitlines())
        events.append((fields.get("event", "message"), fields["data"]))
    return events


def test_chat_without_api_key_reports_unavailable(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    response = client.post("/api/v1/ai/chat", json={"message": "Hello"})

    assert response.status_code == 503
    assert response.json() == {"detail": "The AI assistant is not configured"}


def test_chat_reports_provider_failure_without_leaking_it(client: TestClient) -> None:
    with ai_agent.override(model=_failing_model()):
        response = client.post("/api/v1/ai/chat", json={"message": "Hello"})

    assert response.status_code == 502
    assert "secret detail" not in response.text


def test_stream_without_api_key_sends_an_error_event(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    response = client.post("/api/v1/ai/chat/stream", json={"message": "Hello"})

    assert _events(response.text) == [
        ("error", json.dumps("The AI assistant is not configured")),
        ("message", "[DONE]"),
    ]


def test_stream_reports_provider_failure_as_an_error_event(client: TestClient) -> None:
    with ai_agent.override(model=_failing_model()):
        response = client.post("/api/v1/ai/chat/stream", json={"message": "Hello"})

    events = _events(response.text)
    assert [name for name, _ in events] == ["error", "message"]
    assert "secret detail" not in response.text


@pytest.mark.parametrize("path", ["chat", "chat/stream"])
@pytest.mark.parametrize("message", ["", "   ", "x" * 4001])
def test_message_length_is_limited(client: TestClient, path: str, message: str) -> None:
    with ai_agent.override(model=TestModel()):
        response = client.post(f"/api/v1/ai/{path}", json={"message": message})

    assert response.status_code == 422


def test_chat_stops_a_model_that_never_answers(client: TestClient) -> None:
    calls = 0

    def loop(_messages: list[object], _info: AgentInfo) -> ModelResponse:
        nonlocal calls
        calls += 1
        return ModelResponse(parts=[ToolCallPart("my_account", {})])

    with ai_agent.override(model=FunctionModel(loop)):
        response = client.post("/api/v1/ai/chat", json={"message": "Hello"})

    assert response.status_code == 502
    assert calls <= MAX_REQUESTS
