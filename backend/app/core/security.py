from datetime import timedelta
from uuid import UUID

from evillab_kit import auth
from evillab_kit.auth import get_password_hash as get_password_hash
from evillab_kit.auth import verify_password as verify_password

from app.core.config import settings


def create_access_token(subject: str | UUID, expires_delta: timedelta) -> str:
    return auth.create_access_token(
        subject, expires_delta, signing_key=settings.jwt_signing_key
    )
