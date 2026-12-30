import json
import logging
from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, StringConstraints
from pydantic_ai import AgentRunError, UserError

from app.ai.agent import USAGE_LIMITS, AIAnswer, ai_agent
from app.ai.deps import AgentDeps
from app.api.deps import CurrentUser, SessionDep

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ai", tags=["ai"])

NOT_CONFIGURED = "The AI assistant is not configured"
FAILED = "The AI assistant could not answer"


class ChatRequest(BaseModel):
    message: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)
    ]


@router.post("/chat", response_model=AIAnswer)
async def chat(
    request: ChatRequest,
    session: SessionDep,
    current_user: CurrentUser,
) -> AIAnswer:
    """Run the agent once and return its structured answer."""
    deps = AgentDeps(session=session, user=current_user)
    try:
        result = await ai_agent.run(
            request.message, deps=deps, usage_limits=USAGE_LIMITS
        )
    except UserError as error:
        logger.exception("AI assistant is misconfigured")
        raise HTTPException(
            status.HTTP_503_SERVICE_UNAVAILABLE, NOT_CONFIGURED
        ) from error
    except AgentRunError as error:
        logger.exception("AI assistant run failed")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, FAILED) from error
    return AIAnswer.model_validate(result.output)


@router.post("/chat/stream")
async def chat_stream(
    request: ChatRequest,
    session: SessionDep,
    current_user: CurrentUser,
) -> StreamingResponse:
    """Stream the agent's plain-text answer as server-sent events.

    The status line is already sent when the model fails, so failures arrive as
    an `error` event.
    """
    deps = AgentDeps(session=session, user=current_user)

    async def event_stream() -> AsyncIterator[str]:
        try:
            async with ai_agent.run_stream(
                request.message,
                deps=deps,
                output_type=str,
                usage_limits=USAGE_LIMITS,
            ) as result:
                async for chunk in result.stream_text(delta=True):
                    yield f"data: {json.dumps(chunk)}\n\n"
        except UserError:
            logger.exception("AI assistant is misconfigured")
            yield f"event: error\ndata: {json.dumps(NOT_CONFIGURED)}\n\n"
        except AgentRunError:
            logger.exception("AI assistant stream failed")
            yield f"event: error\ndata: {json.dumps(FAILED)}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
