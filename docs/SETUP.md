
# Setup
- Python 3.11+
- `pip install -r apps/api/requirements.txt -r apps/worker/requirements.txt -r packages/requirements.txt`
- Start API: `uvicorn apps.api.main:app --reload`
- Create run: `curl -XPOST localhost:8000/runs -H 'Content-Type: application/json' -d @examples/taskspec.json`
- Run worker for that run id: `python apps/worker/runner.py <run_id>`
