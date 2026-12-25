from pydantic import BaseModel
from pydantic_ai import Agent, RunContext, UsageLimits
from sqlmodel import select

from app.ai.deps import AgentDeps
from app.core.config import settings
from app.models import Item

# One question should need a tool round and an answer; stop a model that keeps looping.
MAX_REQUESTS = 5
USAGE_LIMITS = UsageLimits(request_limit=MAX_REQUESTS)
MODEL_TIMEOUT_SECONDS = 60


class AIAnswer(BaseModel):
    """Structured response returned by the assistant."""

    answer: str
    used_tool: str | None = None


ai_agent = Agent(
    settings.AI_MODEL,
    deps_type=AgentDeps,
    defer_model_check=True,
    model_settings={"timeout": MODEL_TIMEOUT_SECONDS},
    output_type=AIAnswer,
    instructions=(
        "You are the assistant built into this FastAPI starter. "
        "Answer concisely. Use the available tools when the user asks about "
        "their items or their account; never invent data. "
        "Set used_tool to the name of the tool you used, or null if none."
    ),
)


# Tools share the request's database session, which is not safe to use from two threads.
# `sequential` makes each tool run alone even when the model asks for several at once.
@ai_agent.tool(sequential=True)
def list_my_items(ctx: RunContext[AgentDeps]) -> list[str]:
    """List the titles of items owned by the authenticated user."""
    statement = select(Item).where(Item.owner_id == ctx.deps.user.id)
    return [item.title for item in ctx.deps.session.exec(statement).all()]


@ai_agent.tool(sequential=True)
def my_account(ctx: RunContext[AgentDeps]) -> dict[str, str | bool]:
    """Return a profile summary for the authenticated user."""
    user = ctx.deps.user
    return {
        "email": str(user.email),
        "full_name": user.full_name or "",
        "is_superuser": user.is_superuser,
    }
