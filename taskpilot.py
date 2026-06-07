"""
TaskPilot - A simple AI agent that prioritizes your to-do list.

The agent runs the classic perceive-reason-act loop:
  1. Observe  -> read tasks from tasks.json
  2. Think    -> score each task (urgency + importance - effort)
                 optionally ask an LLM to reason about priority
  3. Act      -> rank tasks and recommend the next one to do
  4. Loop     -> re-run whenever tasks change

Run:
  python taskpilot.py            # one cycle with sample data
  python taskpilot.py --loop     # interactive loop
  python taskpilot.py --llm      # use LLM reasoning (needs ANTHROPIC_API_KEY)
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

TASKS_FILE = Path(__file__).parent / "tasks.json"


# ---------- 1. OBSERVE ----------
def observe(path: Path) -> list[dict]:
    """Read the current task list from disk."""
    if not path.exists():
        print(f"[observe] No task file at {path}. Starting empty.")
        return []
    with open(path) as f:
        tasks = json.load(f)
    print(f"[observe] Loaded {len(tasks)} tasks from {path.name}")
    return tasks


# ---------- 2. THINK ----------
def days_until(deadline: str) -> float:
    """How many days from now until the deadline (can be negative if overdue)."""
    due = datetime.fromisoformat(deadline).replace(tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    return (due - now).total_seconds() / 86400


def score_task(task: dict) -> float:
    """
    Rule-based priority score.
      urgency    = higher when deadline is close (or overdue)
      importance = user-provided weight 1..5
      effort     = small penalty for very large tasks
    """
    d = days_until(task["deadline"])
    urgency = 10.0 if d <= 0 else max(0.0, 10.0 - d)        # 0..10
    importance = float(task.get("importance", 3)) * 2.0     # 2..10
    effort_penalty = float(task.get("effort_hours", 1)) * 0.3
    blocked_penalty = 5.0 if task.get("blocked") else 0.0
    return urgency + importance - effort_penalty - blocked_penalty


def think(tasks: list[dict], use_llm: bool = False) -> list[dict]:
    """Score and rank every task. Returns tasks sorted high-to-low."""
    for t in tasks:
        t["score"] = round(score_task(t), 2)
        t["days_left"] = round(days_until(t["deadline"]), 1)
    ranked = sorted(tasks, key=lambda x: x["score"], reverse=True)

    if use_llm:
        explanation = llm_reason(ranked)
        if explanation:
            ranked[0]["llm_reasoning"] = explanation

    print(f"[think]   Scored {len(ranked)} tasks "
          f"({'with' if use_llm else 'without'} LLM reasoning)")
    return ranked


def llm_reason(ranked: list[dict]) -> str | None:
    """Optional: ask an LLM to explain why the top task should come first."""
    try:
        from anthropic import Anthropic
    except ImportError:
        print("[think]   anthropic package not installed, skipping LLM step")
        return None
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("[think]   ANTHROPIC_API_KEY not set, skipping LLM step")
        return None

    client = Anthropic()
    summary = "\n".join(
        f"- {t['title']} (importance {t.get('importance', 3)}, "
        f"{t['days_left']} days left, {t.get('effort_hours', 1)}h)"
        for t in ranked[:5]
    )
    prompt = (
        "You are an assistant that helps a student prioritize tasks. "
        "Given this ranked task list, explain in 2 short sentences why the "
        "first task should be done next.\n\n" + summary
    )
    resp = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text.strip()


# ---------- 3. ACT ----------
def act(ranked: list[dict]) -> None:
    """Print the ranked plan and the single best next action."""
    if not ranked:
        print("[act]     No tasks to recommend.")
        return

    print("\n  Ranked plan")
    print("  " + "-" * 60)
    for i, t in enumerate(ranked, 1):
        flag = " (BLOCKED)" if t.get("blocked") else ""
        overdue = " OVERDUE" if t["days_left"] < 0 else ""
        print(f"  {i}. [{t['score']:>5}] {t['title']}{flag}{overdue}")
        print(f"       importance {t.get('importance', 3)}, "
              f"{t['days_left']} days left, "
              f"{t.get('effort_hours', 1)}h effort")

    top = ranked[0]
    print("\n  >> NEXT ACTION: " + top["title"])
    if "llm_reasoning" in top:
        print("     Reasoning: " + top["llm_reasoning"])
    print()


# ---------- 4. LOOP ----------
def run_once(use_llm: bool = False) -> None:
    tasks = observe(TASKS_FILE)
    ranked = think(tasks, use_llm=use_llm)
    act(ranked)


def run_loop(use_llm: bool = False) -> None:
    print("TaskPilot interactive loop. Press Enter to re-run, 'q' to quit.\n")
    while True:
        run_once(use_llm=use_llm)
        cmd = input("[loop]    Press Enter to re-run, q to quit: ").strip().lower()
        if cmd == "q":
            print("Goodbye.")
            return


def main() -> int:
    p = argparse.ArgumentParser(description="TaskPilot - simple AI prioritization agent")
    p.add_argument("--loop", action="store_true", help="re-run on demand")
    p.add_argument("--llm", action="store_true", help="use LLM reasoning")
    args = p.parse_args()

    print("=" * 64)
    print("TaskPilot - AI Task Prioritization Agent")
    print("=" * 64)
    if args.loop:
        run_loop(use_llm=args.llm)
    else:
        run_once(use_llm=args.llm)
    return 0


if __name__ == "__main__":
    sys.exit(main())
