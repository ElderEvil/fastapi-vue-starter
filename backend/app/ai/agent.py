from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from sqlmodel import select

from app.ai.deps import AgentDeps
from app.core.config import settings
from app.models import Item


class AIAnswer(BaseModel):
    """Structured response returned by the assistant."""

    answer: str
    used_tool: str | None = None


ai_agent = Agent(
    settings.AI_MODEL,
    deps_type=AgentDeps,
    defer_model_check=True,
    output_type=AIAnswer,
    instructions=(
        "You are the assistant built into this FastAPI starter. "
        "Answer concisely. Use the available tools when the user asks about "
        "their items or their account; never invent data. "
        "Set used_tool to the name of the tool you used, or null if none."
    ),
)


@ai_agent.tool
def list_my_items(ctx: RunContext[AgentDeps]) -> list[str]:
    """List the titles of items owned by the authenticated user."""
    statement = select(Item).where(Item.owner_id == ctx.deps.user.id)
    return [item.title for item in ctx.deps.session.exec(statement).all()]


@ai_agent.tool
def my_account(ctx: RunContext[AgentDeps]) -> dict[str, str | bool]:
    """Return a profile summary for the authenticated user."""
    user = ctx.deps.user
    return {
        "email": str(user.email),
        "full_name": user.full_name or "",
        "is_superuser": user.is_superuser,
    }
