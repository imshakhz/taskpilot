# TaskPilot — An AI Task-Prioritization Agent

A simple AI agent that **observes** your to-do list, **thinks** about which task matters most, and **acts** by ranking your tasks and recommending the single best next action.

Built for the AI Agent course assignment — *"build a simple agent that observes a situation, thinks about it, and takes actions to achieve a goal."*

---

## The real-world problem

People constantly juggle long to-do lists and waste mental energy deciding *what to do next*. Deadlines get missed not because the tasks are hard, but because **prioritizing them is**. Every new task forces a fresh mental comparison against everything else pending.

TaskPilot acts like a tireless assistant: it watches your task list, weighs urgency against importance and effort, and turns a messy backlog into a clear, ordered plan. As tasks change or deadlines approach, the agent re-evaluates and keeps the recommendation current — removing the decision fatigue of figuring out what to tackle first.

## System diagram

![TaskPilot system diagram](system_diagram.png)

The agent runs a four-stage loop:

1. **Observe** — Load tasks (title, deadline, importance, effort, blocked) from `tasks.json`.
2. **Think** — Score each task with a rule-based formula (`urgency + importance − effort − blocked penalty`). Optionally ask an LLM to explain *why* the top task should come first.
3. **Act** — Print the ranked plan and clearly recommend the next action.
4. **Loop** — Re-run on demand whenever tasks change.

## Quick start

```bash
# 1. Clone
git clone https://github.com/<your-username>/taskpilot.git
cd taskpilot

# 2. (Optional) install the LLM client for AI reasoning
pip install -r requirements.txt

# 3. Run once
python taskpilot.py

# 4. Or run the interactive loop
python taskpilot.py --loop

# 5. Add LLM reasoning (needs an API key)
export ANTHROPIC_API_KEY=your_key_here
python taskpilot.py --llm
```

## Example output

```
================================================================
TaskPilot - AI Task Prioritization Agent
================================================================
[observe] Loaded 5 tasks from tasks.json
[think]   Scored 5 tasks (without LLM reasoning)

  Ranked plan
  ------------------------------------------------------------
  1. [16.62] Submit AI Agent project to ECampus
       importance 5, 2.8 days left, 2h effort
  2. [16.43] Reply to professor's email
       importance 4, 1.5 days left, 0.25h effort
  3. [ 12.9] Prepare entrepreneurship group presentation
       importance 4, 4.2 days left, 3h effort
  4. [ 7.17] Wait for teammate to share slide template (BLOCKED)
       importance 3, 3.5 days left, 1h effort
  5. [ 5.24] Read chapter 7 for next week
       importance 2, 8.2 days left, 2h effort

  >> NEXT ACTION: Submit AI Agent project to ECampus
```

## Task format

Each task in `tasks.json` looks like this:

```json
{
  "title": "Submit AI Agent project",
  "deadline": "2026-06-06T23:59:00",
  "importance": 5,
  "effort_hours": 2,
  "blocked": false
}
```

| Field | Meaning |
|---|---|
| `title` | What the task is |
| `deadline` | ISO 8601 datetime |
| `importance` | 1 (low) to 5 (critical) |
| `effort_hours` | Estimated hours of work |
| `blocked` | `true` if waiting on someone else |

## How the scoring works

```
score = urgency + (importance × 2) − (effort_hours × 0.3) − (5 if blocked else 0)
```

Where `urgency` is `10` if overdue, otherwise `max(0, 10 − days_left)`. The penalty for blocked tasks pushes them down so the agent never recommends a task you can't actually start.

## Project structure

```
taskpilot/
├── taskpilot.py        # Agent: observe, think, act, loop
├── tasks.json          # Sample task data
├── system_diagram.png  # Architecture diagram
├── requirements.txt    # Optional LLM dependency
├── README.md
└── LICENSE
```

## License

MIT — see [LICENSE](LICENSE).
