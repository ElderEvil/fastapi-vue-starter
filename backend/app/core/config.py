from typing import Literal, Self

from evillab_kit.config import PsycopgDsn, check_default_secret
from pydantic import (
    EmailStr,
    Field,
    HttpUrl,
    computed_field,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        # Use top level .env file (one level above ./backend/)
        env_file=("../.env", "../.env.local"),
        env_ignore_empty=True,
        extra="ignore",
    )
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str
    JWT_SECRET_KEY: str | None = Field(default=None, min_length=32, repr=False)

    @property
    def jwt_signing_key(self) -> str:
        return self.JWT_SECRET_KEY or self.SECRET_KEY

    # 60 minutes * 24 hours * 8 days = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    FRONTEND_HOST: str = "http://localhost:5173"
    FASTAPI_ENV: Literal["development"] | None = None

    PROJECT_NAME: str
    SENTRY_DSN: HttpUrl | None = None
    DATABASE_URL: PsycopgDsn

    # Optional Pydantic AI assistant. Disabled by default; requires the `ai`
    # optional dependency. Provider API keys (e.g. OPENAI_API_KEY) are read from
    # provider environment variables by Pydantic AI, never stored in settings.
    AI_ENABLED: bool = False
    AI_MODEL: str = "openai:gpt-6.1-sol"

    SMTP_TLS: bool = True
    SMTP_SSL: bool = False
    SMTP_PORT: int = 587
    SMTP_HOST: str | None = None
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    EMAILS_FROM_EMAIL: EmailStr | None = None
    EMAILS_FROM_NAME: str | None = None

    @model_validator(mode="after")
    def _set_default_emails_from(self) -> Self:
        if not self.EMAILS_FROM_NAME:
            self.EMAILS_FROM_NAME = self.PROJECT_NAME
        return self

    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48

    @computed_field  # type: ignore[prop-decorator]
    @property
    def emails_enabled(self) -> bool:
        return bool(self.SMTP_HOST and self.EMAILS_FROM_EMAIL)

    EMAIL_TEST_USER: EmailStr = "test@example.com"
    FIRST_SUPERUSER: EmailStr
    FIRST_SUPERUSER_PASSWORD: str

    @model_validator(mode="after")
    def _enforce_non_default_secrets(self) -> Self:
        development = self.FASTAPI_ENV == "development"
        check_default_secret("SECRET_KEY", self.SECRET_KEY, development=development)
        for host in self.DATABASE_URL.hosts():
            check_default_secret(
                "DATABASE_URL password", host["password"], development=development
            )
        check_default_secret(
            "FIRST_SUPERUSER_PASSWORD",
            self.FIRST_SUPERUSER_PASSWORD,
            development=development,
        )
        return self


settings = Settings()  # type: ignore # ty: ignore[unused-ignore-comment]
