from dataclasses import dataclass

from sqlmodel import Session

from app.models import User


@dataclass
class AgentDeps:
    """Dependencies injected into the AI agent for a single request."""

    session: Session
    user: User
