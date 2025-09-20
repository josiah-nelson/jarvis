
from pathlib import Path
import sys, json, time
from packages.telemetry.story import write_event, write_story

def run_one(run_id: str):
    run_dir = Path("runs") / run_id
    plan_path = run_dir / "plan.json"
    if not plan_path.exists():
        raise SystemExit(f"No plan.json found for run {run_id}")
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    goal = plan.get("intent","(no intent)")
    write_event(run_dir, kind="start", msg="runner started")
    # Simulate work
    for i in range(3):
        time.sleep(0.2)
        write_event(run_dir, kind="step", step=i+1, msg="did a thing")
    write_story(run_dir, goal=goal, decisions=["Used dummy executor"], results=["Wrote events and story"], risks=[])
    write_event(run_dir, kind="end", msg="runner finished")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python apps/worker/runner.py <run_id>")
        raise SystemExit(2)
    run_one(sys.argv[1])
