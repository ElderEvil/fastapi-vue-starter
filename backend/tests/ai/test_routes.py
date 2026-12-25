import json
from collections.abc import Generator, Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

pytest.importorskip("pydantic_ai")

from pydantic_ai.models.test import TestModel

from app.ai.agent import ai_agent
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
