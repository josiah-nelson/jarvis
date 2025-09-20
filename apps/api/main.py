
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
import uuid, json

app = FastAPI(title="Jarvis API v0")
RUNS = Path("runs")

class TaskSpec(BaseModel):
    title: str
    intent: str
    inputs: list[dict] = []
    constraints: dict | None = None
    interfaces_allowed: list[str] = []
    acceptance_tests: list[str] = []
    deliverables: list[str] = []
    timebox_minutes: int | None = None
    autonomy_level: str | None = None

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/runs")
def create_run(spec: TaskSpec):
    run_id = str(uuid.uuid4())
    d = RUNS / run_id
    d.mkdir(parents=True, exist_ok=True)
    (d / "plan.json").write_text(spec.model_dump_json(indent=2), encoding="utf-8")
    return {"run_id": run_id}
