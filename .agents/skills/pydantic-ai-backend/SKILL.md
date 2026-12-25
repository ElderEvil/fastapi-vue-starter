---
name: pydantic-ai-backend
description: Use when working on this template's Pydantic AI backend.
---

# Pydantic AI Backend

The AI assistant is optional and gated behind `settings.AI_ENABLED`, which defaults to `false`.

## Setup and activation

- Install the optional dependency from `backend/`: `uv sync --extra ai`. Root workspace lockfile is updated with `uv lock` from the repo root.
- Enable it by setting `AI_ENABLED=true` and optionally `AI_MODEL` (default `openai:gpt-6.1-sol`) in the root `.env`.
- Provider credentials come from provider environment variables (for example `OPENAI_API_KEY`) read by Pydantic AI. Never add an API-key field to `Settings` and never commit keys to `.env`.
- Keep the `app.ai` and `app.api.routes.ai` imports guarded by `settings.AI_ENABLED` in `app/api/main.py`; the base install must import and collect tests without `pydantic-ai` installed.

## Agent conventions

- Define request dependencies in `app/ai/deps.py` as `AgentDeps(session: Session, user: User)`.
- Build the module-level agent in `app/ai/agent.py` with `Agent(settings.AI_MODEL, deps_type=AgentDeps, defer_model_check=True, output_type=<pydantic model>, instructions=...)`. `defer_model_check=True` lets the module import without a provider API key; the model is resolved on first real run.
- Tools access request state only through `ctx: RunContext[AgentDeps]` (for example `ctx.deps.session.exec(...)` and `ctx.deps.user`). Never use global sessions or hardcoded users.
- To add a tool: write a typed function taking `ctx: RunContext[AgentDeps]`, add a clear docstring (it becomes the tool description), and decorate it with `@ai_agent.tool`. Keep tools synchronous unless they need async I/O.
- Return the typed output from `POST /ai/chat`; `POST /ai/chat/stream` overrides `output_type=str` per run and streams `text/event-stream` SSE.

## Tests and checks

- Tests live in `backend/tests/ai/` and must make zero network calls and need no Postgres or API key.
- Use `pydantic_ai.models.test.TestModel` and `pydantic_ai.models.function.FunctionModel`, plus `ai_agent.override(model=...)` and dependency overrides for `get_db` / `get_current_user`. Set `models.ALLOW_MODEL_REQUESTS = False`.
- Use an in-memory SQLModel SQLite engine with `connect_args={"check_same_thread": False}` and `StaticPool`; `tests/ai/conftest.py` overrides the root autouse `db` fixture so Postgres is never touched.
- Guard AI test modules with `pytest.importorskip("pydantic_ai")`.
- Run from `backend/`: `env -u PYTHONPATH uv run --extra ai pytest tests/ai -q`, `uv run --extra ai ruff check app tests`, `uv run --extra ai mypy app/ai app/api/routes/ai.py`.

## Bundled skills

Pydantic AI's coding-agent skills are vendored as real files under `.agents/skills/` and mirrored in `.claude/skills/` so the repo works without `.venv`.
Refresh from `backend/` after upgrading `pydantic-ai`:

```bash
cd backend && uv sync --extra ai && cd ..
uvx library-skills --all --claude --yes
for dir in .agents/skills .claude/skills; do
  for link in "$dir"/*; do
    if [ -L "$link" ]; then
      target=$(readlink -f "$link") && rm "$link" && cp -rL "$target" "$link"
    fi
  done
done
```

`uvx library-skills --all --claude --yes` also refreshes the `library-skills` skill; do not delete it. The `uvx library-skills --copy` flag can copy files instead of symlinks on fresh installs.
