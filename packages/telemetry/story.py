
from pathlib import Path
from datetime import datetime
import json

def write_event(run_dir: Path, **evt):
    run_dir.mkdir(parents=True, exist_ok=True)
    line = {"ts": datetime.utcnow().isoformat(), **evt}
    with open(run_dir / "events.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")

def write_story(run_dir: Path, goal: str, decisions: list[str], results: list[str], risks: list[str]):
    md = ["# Story of Work", "", f"**Goal:** {goal}", "", "## Decisions"]
    md += [f"- {d}" for d in decisions] or ["- (none)"]
    md += ["", "## Results"]
    md += [f"- {r}" for r in results] or ["- (none)"]
    md += ["", "## Risks"]
    md += [f"- {r}" for r in risks] or ["- (none)"]
    (run_dir / "story-of-work.md").write_text("\n".join(md), encoding="utf-8")
