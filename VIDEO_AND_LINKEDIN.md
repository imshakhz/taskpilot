# TaskPilot — Demo Video Script & LinkedIn Post

Use these drafts for the video upload (ECampus) and the LinkedIn post.

---

## 1. Demo video script (~90 seconds)

Record your screen showing the terminal and `tasks.json`. Read this aloud
at a natural pace — adjust the wording so it sounds like *you*.

> Hi, I'm Shahboz, student ID 23013118. For our AI Agent assignment, I
> built **TaskPilot** — a simple agent that prioritizes a student's to-do
> list. It solves a real problem: deadlines get missed not because tasks
> are hard, but because deciding *what to do next* is exhausting.
>
> The agent follows the classic observe–think–act loop. Let me show it.
>
> [open `tasks.json`]
>
> Here's the input — a list of tasks with a deadline, importance,
> estimated effort, and a blocked flag.
>
> [run `python taskpilot.py`]
>
> First, the agent **observes** — it loads the five tasks. Then it
> **thinks** — it scores each task with urgency from the deadline, plus
> importance, minus an effort penalty, minus a penalty for blocked
> tasks. Then it **acts** — it prints the ranked plan and clearly
> recommends the single next action.
>
> Notice the blocked task is pushed down, even though it's important —
> the agent never recommends something I can't actually start.
>
> [run `python taskpilot.py --llm`] *(optional, if you have an API key)*
>
> With the `--llm` flag, it also asks Claude to explain *why* the top
> task should come first, in plain English.
>
> The agent then **loops** — every time my task list changes, the
> priorities re-evaluate automatically.
>
> The code, the system diagram, and the docs are on my GitHub — link in
> the description. Thanks for watching.

**Recording tips**
- Use OBS, QuickTime, or your phone — anything that captures audio.
- Keep it under two minutes. Faster is better.
- Show the terminal output clearly; pause for half a second on the
  "NEXT ACTION" line so it's easy to read.

---

## 2. LinkedIn post

Copy-paste this and replace `<YOUR_GITHUB_URL>` and the professor's
LinkedIn handle. Attach `system_diagram.png` as the post image.

---

🚀 Just shipped my first AI agent: **TaskPilot**.

It's a simple Python agent that solves a problem every student knows
too well — *deciding what to do next*. Long to-do lists drain mental
energy, and deadlines get missed because prioritizing is hard, not
because the work is.

TaskPilot watches your task list and runs the classic
**observe → think → act → loop**:

🔹 *Observe* — load tasks (title, deadline, importance, effort)
🔹 *Think* — score each task on urgency + importance − effort, with
optional LLM reasoning for "why this one first"
🔹 *Act* — print a ranked plan and recommend the single next action
🔹 *Loop* — re-evaluate whenever tasks change

The intelligence comes from the reasoning step — no model training
needed. It even handles blocked tasks so the agent never recommends
something you can't start.

Built as part of my AI Agent course assignment, supervised by
Prof. **Muhammad Zubair Islam** — tagging you to verify, sir 🙌
*(replace this line with @ProfMuhammadZubairIslam once you find his profile)*

🔗 GitHub: <YOUR_GITHUB_URL>

#AI #Agents #Python #LLM #StudentProject #Anthropic #Claude

---

## 3. GitHub upload checklist

1. Create a new **public** repo on GitHub called `taskpilot`.
2. From the unzipped project folder, run:

   ```bash
   git init
   git add .
   git commit -m "Initial commit: TaskPilot AI agent"
   git branch -M main
   git remote add origin https://github.com/<your-username>/taskpilot.git
   git push -u origin main
   ```

3. Open the repo on GitHub and confirm the README renders with the
   system diagram visible.
4. Copy that repo URL into the LinkedIn post above.

---

## 4. Submission checklist

- [ ] Demo video recorded and uploaded to ECampus
- [ ] GitHub repo is **public** and README looks clean
- [ ] LinkedIn post published with diagram + GitHub link
- [ ] Professor tagged in the post for verification
