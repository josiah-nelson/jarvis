# Jarvis (v0) — Hybrid Agent Runtime

This is a minimal vertical slice: API to create runs, a Worker that executes a TaskSpec, autonomy guards, and telemetry that emits `events.jsonl` and `story-of-work.md` under `runs/<id>/`.

## Quickstart
- Create a venv (Python 3.11+). Install app deps with `pip install -r apps/api/requirements.txt -r apps/worker/requirements.txt -r packages/requirements.txt`.
- Start API: `uvicorn apps.api.main:app --reload`
- Create a run: `curl -XPOST localhost:8000/runs -H 'Content-Type: application/json' -d @examples/taskspec.json`
- Execute (local): `python apps/worker/runner.py <run_id>`

For Docker users, see `infra/docker-compose.yml`.
