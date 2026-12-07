# FDE Helpdesk Agent

## Goal

Support-ticket triage agent: classify, look up context, draft, route; risky actions need human approval.

Built with FastAPI and Postgres.

## Setup

Requires [uv](https://docs.astral.sh/uv/getting-started/installation/) and
[Docker](https://docs.docker.com/get-started/get-docker/).

```sh
uv sync
cp .env.example .env
```

uv installs everything into `.venv`. If you don't have Python 3.13, uv downloads
its own copy and leaves your system Python alone.

## Run

```sh
docker compose up -d --wait
uv run fastapi dev app/main.py
```

- API docs: http://localhost:8000/docs
- App health: http://localhost:8000/health
- Database health: http://localhost:8000/health/db

## Develop

```sh
uv run pytest          # needs Postgres running
uv run ruff check .
uv run ruff format .
uv add <package>
```

`docker compose down` stops Postgres and keeps its data; adding `-v` deletes the data.
