# FDE Helpdesk Agent

## Goal

Support-ticket triage agent: classify, look up context, draft, route; risky actions need human approval.

Built with FastAPI and Postgres.

## Setup

Requires micromamba and Docker. The micromamba env supplies Python and uv;
uv installs the project's dependencies into `.venv`.

```sh
micromamba create -f environment.yml
micromamba activate fde-helpdesk-agent
uv sync
cp .env.example .env
```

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
