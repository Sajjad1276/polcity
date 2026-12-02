# PolCity

**Your group. Your country. Your chaos.**

PolCity is a Telegram group game in which each participating group becomes a fictional country. The product focuses on shared identity, light satire, collective decisions, and a persistent country history.

## Project status

Foundation scaffold only. Product flows, game rules, content engine, database models, and Telegram interactions are intentionally not implemented yet.

## Runtime

- Python 3.12
- aiogram 3
- PostgreSQL (async SQLAlchemy)
- Railway deployment from the `main` branch only

## Local setup

1. Copy `.env.example` to `.env`.
2. Fill in `BOT_TOKEN` and `DATABASE_URL`.
3. Install dependencies: `pip install -e .[dev]`.
4. Run: `python -m app`.

## Health check

The HTTP endpoint `/health` is exposed on Railway's `PORT` (defaults to 8080). It does not expose secrets or database details.

## Deployment policy

- `main` is the only deployment branch.
- Do not create staging, development, or feature branches for this project.
- Commit coherent changes directly to `main`.
- Railway production service tracks `main`.

## Configuration

See `.env.example`. Never commit `.env`, bot tokens, database passwords, or Railway credentials.
