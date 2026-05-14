# Lesson 3: Iterative Workflow

**Time:** ~20 min | **Difficulty:** Beginner | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- Why small, focused tasks outperform large vague ones
- How to decompose a complex feature into Claude-friendly steps
- When to start a fresh conversation vs. continue one

---

## The core rule

**One task per conversation. One conversation per concern.**

Claude Code works best when each session has a clear, bounded goal. Long conversations with many topic changes cause Claude to lose track of earlier context and make mistakes that reference stale information.

---

## Small tasks vs. large tasks

### Large task (problematic)
```
Build me a user authentication system with registration, login, 
logout, password reset, email verification, and rate limiting.
```

This asks Claude to:
- Make dozens of decisions without your input
- Touch many files at once
- Produce a large diff that's hard to review
- Risk getting 80% right but leaving hidden errors in the other 20%

### Same goal, broken into steps (better)
```
Session 1: Create the User model with email + password hash fields
Session 2: Add a registration endpoint that creates a User
Session 3: Add a login endpoint that returns a session token
Session 4: Add a logout endpoint
Session 5: Add password reset flow
Session 6: Add email verification
Session 7: Add rate limiting middleware
```

Each session produces a small, reviewable diff. You commit after each one. If a session goes wrong, you lose one step, not the whole system.

---

## The workflow pattern

```
1. Define one clear goal
2. Ask Claude to implement it
3. Review the diff carefully
4. Run tests
5. If good: commit
6. If not: provide specific correction in the same session
7. Repeat from 1 for the next goal
```

---

## When to start a fresh conversation

Start a new conversation (use `/clear` or open a new session) when:

- You've finished a task and committed the result
- The conversation has gone in an unproductive direction
- Claude seems confused about earlier context
- You're switching to a completely different part of the codebase
- A previous failed attempt has polluted the context

**Stay in the same conversation** when:
- You're iterating on the same change (fixing Claude's output)
- Providing clarification on what you asked for
- Making a small follow-on change to what was just done

---

## Decomposing a feature: worked example

**Goal:** Add CSV export to a user list page

**Bad approach:** "Add CSV export to the user list"

**Good decomposition:**

1. "Add a `to_csv_row()` method to the `User` model that returns a list of strings in this order: [id, email, created_at]"
2. "Add a `export_users_csv()` function in `utils/export.py` that takes a queryset and returns a CSV string using the `to_csv_row()` method"
3. "Add a `/users/export` GET endpoint in `api/views.py` that calls `export_users_csv()` and returns it as a file download with `Content-Disposition: attachment`"
4. "Write tests for `export_users_csv()` covering: empty queryset, single user, multiple users"

Notice each step:
- References specific files and functions
- Builds on what was just built
- Is small enough to review in 2 minutes

---

## Exercise: Decompose a feature

Pick one of the following features and write out a step-by-step decomposition, as specific as the example above:

**Option A:** Add a function that reads a CSV file and returns a list of dicts, with a test file

**Option B:** Add a command-line argument parser to a Python script

**Option C:** Add logging to an existing module

Write your decomposition in `lessons/exercises/03_decomposition.md`, then implement the first step with Claude Code.

---

## The "5-minute review" rule

If you can't review a Claude-produced diff in 5 minutes, the task was too large. Break it down further next time.

---

## Key takeaway

Treat Claude Code like a skilled contractor: give one clear job at a time, review the work, then give the next job. Don't hand over the whole project and walk away.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 3.

**Next lesson:** [Lesson 4 — Managing Context](04_context_management.md)
