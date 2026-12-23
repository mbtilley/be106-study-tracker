# Language Study Tracker

A Flask API for logging personal language practice. The planned core resource
is a study session, including language, date, duration and activities. Each
signed-in learner will manage their own sessions.

## Local setup

Requires Python 3.10+ and Git.

```sh
git clone --branch unit-1 https://github.com/mbtilley/be106-study-tracker.git
cd be106-study-tracker
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Set independent random values for `SECRET_KEY` and `JWT_SECRET` in your local
.env file. Generate each value with `python -c "import secrets; print(secrets.token_hex(32))"`.
Keep the generated values private.

## Environment configuration

| Variable | Purpose |
| --- | --- |
| SECRET_KEY | Flask session secret |
| JWT_SECRET | Token signing secret, at least 32 bytes |
| DATABASE_URL | Development database URI (default sqlite:///dev.db) |
| TEST_DATABASE_URL | Isolated test database URI (default sqlite:///test.db) |
| PRODUCTION_DATABASE_URL | Required database URI for production |

All real secrets belong in the local environment. The committed .env.example
has placeholders. The factory accepts development, testing or production.

## Run the skeleton

```sh
flask --app study_tracker:create_app run --host 127.0.0.1 --port 5003
curl -i http://127.0.0.1:5003/health
```

The health endpoint returns HTTP 200 and `{"status":"ok"}`. The root route responds with the service name. Port 5003 avoids macOS's
common port 5000 conflict. Use another free port if needed.

## Database migrations

This Unit 1 skeleton initializes Flask-SQLAlchemy and Flask-Migrate. No
database models or migration revisions are present yet. Once the first model
and migration are added, a fresh clone will apply the committed revisions with
`flask --app study_tracker:create_app db upgrade`.

## Project layout

- `study_tracker/__init__.py` creates and configures the Flask app.
- `study_tracker/config.py` defines the environment profiles.
- `study_tracker/extensions.py` defines unbound extensions.
- `study_tracker/blueprints/` contains feature routes.
- `api-design.md` records the planned HTTP contract.

The .venv, .env, local SQLite databases and caches are ignored by Git.
