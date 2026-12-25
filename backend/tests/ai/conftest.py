import pytest


@pytest.fixture(scope="session", autouse=True)
def db() -> None:
    """Override the repo-wide autouse DB fixture: AI tests need no Postgres."""
    return None
