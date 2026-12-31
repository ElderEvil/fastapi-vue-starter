# FastAPI + Vue Starter

A production-ready starter built on
[fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template),
with the frontend rewritten in **Vue 3** and an **optional Pydantic AI** integration.

The backend uses [evillab-kit](https://github.com/ElderEvil/evillab-kit) for UTC timestamps, paginated responses, request IDs and application errors.

## Stack

- ⚡ **FastAPI** backend: SQLModel, Pydantic, PostgreSQL, JWT auth, email password
  recovery, Alembic migrations, pytest.
- 🚀 **Vue 3** frontend (this fork): Vite+ (Vite 8 / Rolldown, Oxlint + Oxfmt via Oxc, `vp` CLI) on pnpm 12, TypeScript, Vue Router, TanStack Query
  for Vue, Tailwind CSS v4, hand-written shadcn-vue style primitives, lucide icons,
  vue-sonner toasts, zod validation, generated OpenAPI client (`@hey-api/openapi-ts`).
  Built into `backend/app/frontend` and served by FastAPI on the same domain.
- 🧪 **Playwright** end-to-end tests (the upstream suite, passing against the Vue UI).
- 🤖 **Pydantic AI** (optional): a chat agent with typed output, a streaming SSE
  endpoint, two dependency-aware tools, and tests that run offline with
  `TestModel`/`FunctionModel`. Off by default.
- 🐋 Docker Compose with Traefik, Mailpit and PostgreSQL; GitHub Actions CI/CD.
- ✉️ [Maizzle](https://maizzle.com/docs) for email templates
  ([backend/README.md](./backend/README.md)).

## Use it

Click **Use this template** on GitHub, or:

```bash
git clone <your-repo-url> my-project && cd my-project
```

## Quick start (local)

Podman users can run `podman compose up -d db mailpit` or use the [standalone instructions](development.md#standalone-podman).

```bash
docker compose up -d db mailpit          # Postgres + Mailpit

cd backend
uv sync
uv run bash scripts/prestart.sh          # migrate + create first superuser
uv run fastapi dev                       # API on :8000

# in another terminal, from the repo root (Node 22.18+ / 24.11+, pnpm 12+)
pnpm install
pnpm dev                                 # Vite+ dev server on :5173
```

After setup, Zed’s **FastAPI Vue: Start dev servers** task launches both servers. Sign in and visit [the styleguide](http://localhost:5173/styleguide) to explore the theme and components.

Open <http://localhost:8000/docs> for the API and <http://localhost:8000> once the
frontend is built (`pnpm run build`). Full details:
[development.md](./development.md), [deployment.md](./deployment.md),
[deployment-docker-compose.md](./deployment-docker-compose.md).

## Optional Pydantic AI assistant

The AI code is a self-contained module that the base install never imports:

```bash
cd backend
uv sync --extra ai                       # installs pydantic-ai>=2.84,<3
```

Enable it in `.env`:

```dotenv
AI_ENABLED=true
AI_MODEL=openai:gpt-6.1-sol              # any pydantic-ai model string
```

Provider credentials come from the provider's own environment variable (for example
`OPENAI_API_KEY`) — not from `Settings`, not from committed `.env`.

With `AI_ENABLED=true` two routes appear under `/api/v1/ai`:

- `POST /ai/chat` — `{"message": "..."}` → typed `AIAnswer {answer, used_tool}`.
- `POST /ai/chat/stream` — same body, SSE `text/event-stream` of text deltas.

Messages are limited to 4000 characters and a question to five model requests.
Without a provider key `/ai/chat` answers 503, and 502 when the provider fails; the
stream sends the same text as an `error` event. There is no per-user rate limit, so
add one before opening the assistant to the public.

The agent (`backend/app/ai/agent.py`) receives the DB session and current user as
`AgentDeps` via `RunContext` and ships two tools — `list_my_items`, `my_account` —
that read the authenticated user's data. Tests live in `backend/tests/ai/` and run
with no database, network or API keys:

```bash
cd backend
env -u PYTHONPATH uv run --extra ai pytest tests/ai -q
```

Useful starting points: `backend/app/ai/deps.py`, `backend/app/ai/agent.py`,
`backend/app/api/routes/ai.py`. To add a tool, decorate a function on the agent
with `@ai_agent.tool` and take `ctx: RunContext[AgentDeps]`.

## Agent skills

`.agents/skills/` (mirrored in `.claude/skills/`) contains:

- `pydantic-ai-backend` — this repo's conventions for the AI module.
- Pydantic AI's own bundled skills (`building-pydantic-ai-agents`,
  `advising-pydantic-ai-repos`, migration skills, …) vendored as real files.
- `fastapi`, `sqlmodel`, `typer`, `library-skills` — framework skills from the
  same install.

Refresh the vendored skills after upgrading dependencies with
`uvx library-skills --all --claude --yes` (then re-copy any symlinks as real
files before committing). [AGENTS.md](./AGENTS.md) holds the repo commands and
layout for coding agents.

## Keeping in sync with upstream

```bash
git remote add upstream https://github.com/fastapi/full-stack-fastapi-template.git
git fetch upstream
git merge upstream/master                # resolve conflicts in frontend/ by keeping ours
```

Rules of thumb:

- **Backend, compose, CI, docs**: take upstream changes as-is.
- **Frontend**: keep this port. If upstream changes a frontend behavior you want,
  port the change by hand. `git checkout --ours frontend/` on conflict is the
  starting point, then port what matters.

## Tests

```bash
# Backend (needs Postgres; `docker compose up -d db` first, or point DATABASE_URL at one)
cd backend && uv run pytest -q

# Frontend format check, lint, typecheck and production build
pnpm run check && pnpm run build

# End-to-end (needs the stack running; defaults to localhost:5173)
cd frontend && pnpm exec playwright test --project=chromium
```

## Frontend notes

- Pages: login, signup, recover password, reset password, dashboard, items CRUD,
  settings (profile / password / delete account), admin users, 404.
- The generated API client in `frontend/src/client/` is framework-neutral and kept
  as upstream generates it: `cd frontend && pnpm run generate-client`.
- Frontend scripts run through the project-local [Vite+](https://viteplus.dev/)
  CLI (`vp`, installed by `vite-plus`); `pnpm exec vp toolchain` prints the
  bundled Vite, Rolldown, Vitest and Oxc versions.
- Linting and formatting use **Oxc** via Vite+ (`vp lint`/`vp fmt`/`vp check`,
  configured in the root `vite.config.ts`); `pnpm run fmt` formats.
- Theme: dark by default, light/system switchable, persisted in
  `localStorage['vite-ui-theme']`.
- Sign-in stores the JWT in `localStorage['access_token']` (same contract as
  upstream, which the e2e setup relies on). Harden to httpOnly cookies if your
  threat model needs it.

## Credits and license

Built on [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template)
(MIT). See [LICENSE](./LICENSE) and [release-notes.md](./release-notes.md) for
upstream history.

## Appearance

The appearance menu previews four palettes in Light, Dark or System mode. The browser remembers the palette and mode separately. Set `VITE_DEFAULT_PALETTE` at build time to `catppuccin` (default), `blood`, `hemo` or `hetzner`.

[Catppuccin](https://github.com/catppuccin/palette) uses Latte and Mocha ([license](docs/LICENSE.catppuccin)). [Blood and Hemo](https://github.com/kimusan/blood-theme) use custom light variants ([license](docs/LICENSE.blood)).
