import threading
import time
from collections.abc import Iterator
from typing import Any
from unittest.mock import patch

import pytest

pytest.importorskip("pydantic_ai")

from pydantic_ai import ModelResponse, ToolCallPart, models
from pydantic_ai.models.function import AgentInfo, FunctionModel
from pydantic_ai.models.test import TestModel
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.ai.agent import AIAnswer, ai_agent
from app.ai.deps import AgentDeps
from app.models import Item, User

models.ALLOW_MODEL_REQUESTS = False


@pytest.fixture
def deps() -> Iterator[AgentDeps]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        alice = User(
            email="alice@example.com",
            hashed_password="not-a-real-hash",
            full_name="Alice",
        )
        bob = User(
            email="bob@example.com",
            hashed_password="not-a-real-hash",
            full_name="Bob",
        )
        session.add_all([alice, bob])
        session.commit()
        session.refresh(alice)
        session.refresh(bob)
        session.add_all(
            [
                Item(title="Alice item", owner_id=alice.id),
                Item(title="Bob item", owner_id=bob.id),
            ]
        )
        session.commit()
        yield AgentDeps(session=session, user=alice)
    engine.dispose()


def _tool_then_answer(tool_name: str, answer_key: str) -> FunctionModel:
    """FunctionModel that calls one tool once, then submits structured output."""

    def model_function(messages: list[object], info: AgentInfo) -> ModelResponse:
        for message in messages:
            for part in getattr(message, "parts", []):
                if getattr(part, "part_kind", None) == "tool-return":
                    return ModelResponse(
                        parts=[
                            ToolCallPart(
                                "final_result",
                                {
                                    "answer": f"{answer_key}: {part.content}",
                                    "used_tool": tool_name,
                                },
                            )
                        ]
                    )
        assert tool_name in [tool.name for tool in info.function_tools]
        return ModelResponse(parts=[ToolCallPart(tool_name, {})])

    return FunctionModel(model_function)


def test_list_my_items_reads_user_items_through_deps(deps: AgentDeps) -> None:
    model = _tool_then_answer("list_my_items", "items")
    result = ai_agent.run_sync("What items do I own?", deps=deps, model=model)

    assert isinstance(result.output, AIAnswer)
    assert result.output.used_tool == "list_my_items"
    assert "Alice item" in result.output.answer
    assert "Bob item" not in result.output.answer


def test_my_account_uses_authenticated_user(deps: AgentDeps) -> None:
    model = _tool_then_answer("my_account", "account")
    result = ai_agent.run_sync("Show my account", deps=deps, model=model)

    assert result.output.used_tool == "my_account"
    assert "alice@example.com" in result.output.answer
    assert "Alice" in result.output.answer


def test_test_model_runs_tools_and_returns_typed_output(deps: AgentDeps) -> None:
    result = ai_agent.run_sync("Hello", deps=deps, model=TestModel())

    assert isinstance(result.output, AIAnswer)
    assert result.output.answer
    assert result.usage.tool_calls == 2


def test_tools_never_use_the_session_at_the_same_time(deps: AgentDeps) -> None:
    """A Session is not safe to share, and models may ask for several tools at once."""
    busy = threading.Lock()
    overlaps = 0
    real_exec = deps.session.exec

    def watched_exec(*args: Any, **kwargs: Any) -> Any:
        nonlocal overlaps
        if not busy.acquire(blocking=False):
            overlaps += 1
            return real_exec(*args, **kwargs)
        try:
            time.sleep(0.02)
            return real_exec(*args, **kwargs)
        finally:
            busy.release()

    def model_function(messages: list[Any], _info: AgentInfo) -> ModelResponse:
        if len(messages) == 1:
            return ModelResponse(
                parts=[ToolCallPart("list_my_items", {}) for _ in range(4)]
            )
        return ModelResponse(parts=[ToolCallPart("final_result", {"answer": "done"})])

    with patch.object(deps.session, "exec", watched_exec):
        result = ai_agent.run_sync(
            "Items?", deps=deps, model=FunctionModel(model_function)
        )

    assert result.output.answer == "done"
    assert overlaps == 0
