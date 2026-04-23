# Lesson 2: Project Context with CLAUDE.md

**Time:** ~20 min | **Difficulty:** Beginner | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- What CLAUDE.md is and why it matters
- What to put in it (and what to leave out)
- How to write one for this repo

---

## What is CLAUDE.md?

`CLAUDE.md` is a file you place at the root of your project. Claude Code reads it automatically at the start of every session. It's your way of giving Claude permanent context about your project — so you don't have to re-explain things every time.

Think of it as onboarding documentation written for an AI collaborator.

---

## Why it matters

Without CLAUDE.md, every new Claude Code session starts from scratch:
- Claude doesn't know your test command
- Claude doesn't know your code style preferences
- Claude doesn't know your project's architecture
- Claude doesn't know which files to avoid

With a good CLAUDE.md, Claude Code immediately knows how to work in your project.

---

## What to put in CLAUDE.md

### Always include

**1. How to run tests**
```markdown
## Testing
Run tests: `pytest tests/ -v`
Run a single test: `pytest tests/test_utils.py::test_parse_date -v`
```

**2. How to run the project**
```markdown
## Running
Start dev server: `python manage.py runserver`
```

**3. Project structure (brief)**
```markdown
## Structure
- `src/` — application code
- `tests/` — mirrors src/ structure
- `scripts/` — one-off utilities, not tested
```

**4. Style and conventions**
```markdown
## Conventions
- Python 3.11+, type hints on all public functions
- snake_case for everything except class names
- No f-strings with side effects
```

**5. What NOT to touch**
```markdown
## Off-limits
- `legacy/` — frozen, do not modify
- `config/prod.yaml` — managed by infrastructure team
```

### Optional but useful

- Key architectural decisions and why they were made
- External dependencies that need explanation
- Known gotchas or tricky areas
- How to set up the dev environment

---

## What to leave out

- Obvious things ("this is a Python project")
- Things that change often (keep CLAUDE.md stable)
- Long design docs (link to them instead)
- Anything that belongs in real documentation

CLAUDE.md should be concise — a few hundred lines at most. If it gets very long, Claude reads less of each section.

---

## CLAUDE.md placement

```
project/
├── CLAUDE.md              ← read in every session
├── src/
│   ├── CLAUDE.md          ← read when working in src/
│   └── utils/
│       └── CLAUDE.md      ← read when working in utils/
```

You can have nested CLAUDE.md files for subdirectories. Useful when a submodule has its own conventions.

---

## Exercise: Write a CLAUDE.md for this repo

Create `/home/user/python_exercises/CLAUDE.md` with content relevant to this tutorial project.

Here's a starter template — fill in the specifics:

```markdown
# python_exercises

A collection of Python exercises used with Claude Code.

## Testing
(How should tests be run here?)

## Structure
(What does each folder contain?)

## Conventions
(Any style rules Claude should follow?)

## Notes for Claude
(Anything else Claude should know?)
```

Once written, start a new Claude Code session (or use `/clear`) and notice that Claude immediately knows the context.

---

## Verifying it works

After creating your CLAUDE.md, ask Claude Code:
```
What test command should I use in this project?
```

If it answers correctly from your CLAUDE.md, the file is working.

---

## Key takeaway

CLAUDE.md is the most cost-effective investment in a Claude Code project. Write it once, get better responses forever.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 2.

**Next lesson:** [Lesson 3 — Iterative Workflow](03_iterative_workflow.md)
