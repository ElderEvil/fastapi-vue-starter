import json
from collections.abc import AsyncIterator

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.ai.agent import AIAnswer, ai_agent
from app.ai.deps import AgentDeps
from app.api.deps import CurrentUser, SessionDep

router = APIRouter(prefix="/ai", tags=["ai"])


class ChatRequest(BaseModel):
    message: str


@router.post("/chat", response_model=AIAnswer)
async def chat(
    request: ChatRequest,
    session: SessionDep,
    current_user: CurrentUser,
) -> AIAnswer:
    """Run the agent once and return its structured answer."""
    deps = AgentDeps(session=session, user=current_user)
    result = await ai_agent.run(request.message, deps=deps)
    return AIAnswer.model_validate(result.output)


@router.post("/chat/stream")
async def chat_stream(
    request: ChatRequest,
    session: SessionDep,
    current_user: CurrentUser,
) -> StreamingResponse:
    """Stream the agent's plain-text answer as server-sent events."""
    deps = AgentDeps(session=session, user=current_user)

    async def event_stream() -> AsyncIterator[str]:
        async with ai_agent.run_stream(
            request.message, deps=deps, output_type=str
        ) as result:
            async for chunk in result.stream_text(delta=True):
                yield f"data: {json.dumps(chunk)}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
