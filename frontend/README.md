# FastAPI Project - Frontend

The frontend is built with [Vite](https://vitejs.dev/), [Vue 3](https://vuejs.org/), [TypeScript](https://www.typescriptlang.org/), [TanStack Query (Vue)](https://tanstack.com/query), [Vue Router](https://router.vuejs.org/), [Tailwind CSS](https://tailwindcss.com/), and shadcn-vue style primitives.

## Requirements

- Node.js 22.18+ or 24.11+ (Vite+ requires one of these)
- [pnpm](https://pnpm.io/) 12+
- Vite+ (`vite-plus`, installed as a project dev dependency; scripts run the local `vp` CLI, with Oxc powering lint and format via `vp lint` / `vp fmt` / `vp check`)

## Quick Start

From the project root, install the dependencies and start the frontend development server:

```bash
pnpm install
pnpm dev
```

Then open <http://localhost:5173/> in your browser.

Run `uv run bash scripts/prestart.sh` and `uv run fastapi dev` from the `backend` directory, with PostgreSQL running in Docker Compose. See [../development.md](../development.md) for the complete setup.

To serve the frontend with FastAPI, run `pnpm run build` from the project root (or `frontend/`) and open `http://localhost:8000`.

Check `frontend/package.json` to see the other available commands.
