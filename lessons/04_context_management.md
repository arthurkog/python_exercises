# Lesson 4: Managing Context

**Time:** ~15 min | **Difficulty:** Intermediate | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- How Claude's context window affects response quality
- When and how to use `/compact`
- Strategies for long-running work sessions

---

## The context window problem

Every message in a Claude Code conversation — your prompts, Claude's responses, file contents, tool outputs — consumes tokens from a fixed context window. As the window fills up:

1. Earlier messages get summarized or dropped
2. Claude may "forget" decisions made early in the session
3. Response quality can degrade subtly
4. Claude may contradict earlier work without realizing it

You won't always get a warning. The degradation is gradual.

---

## Signs your context is getting stale

- Claude repeats something it already did
- Claude contradicts a constraint you set earlier
- Responses seem less precise than earlier in the session
- Claude doesn't seem to "remember" that a file was already modified
- You're getting suggestions that ignore prior decisions

When you notice these signs, it's time to manage context.

---

## The `/compact` command

`/compact` summarizes the current conversation into a compact form, freeing up context space while preserving the key decisions and state.

**Use it when:**
- You've been in a session for a while and are starting a new sub-task
- The conversation is long but you want to continue working
- You're seeing early signs of context degradation

**The cost:** Some nuance from earlier in the conversation may be lost. That's usually fine if the earlier work is already committed to git.

---

## The `/clear` command

`/clear` (or starting a new session) wipes the conversation entirely and starts fresh.

**Use it when:**
- You've finished a task and committed it
- A session went badly and you want a clean start
- You're switching to a completely different task

Because CLAUDE.md is re-read at session start, you don't lose project context — you only lose the conversation history.

---

## Strategy: commit as you go

The best context management strategy is committing frequently. Once code is in git:
- You can start a fresh session without losing work
- Claude can read the committed files directly rather than relying on conversation memory
- If the session degrades, you only lose the in-progress work, not everything

```
[work on feature A] → commit → /clear → [work on feature B]
```

vs.

```
[work on feature A] → [work on feature B, context degrading] → messy result
```

---

## Strategy: anchor prompts

When continuing a long session, start your next prompt with a brief recap:

```
We're adding CSV export to the user module. So far we've added 
to_csv_row() to the model and export_users_csv() to utils/export.py.
Next: add the /users/export endpoint to api/views.py.
```

This re-anchors Claude's attention to the current state, compensating for any drift.

---

## Strategy: read files explicitly

Instead of relying on Claude to remember what's in a file from earlier in the session, ask it to read the file again:

```
Read api/views.py, then add a /users/export GET endpoint
```

This ensures Claude is working from the current file state, not a stale memory.

---

## Exercise: context health check

1. Start a Claude Code session and work through a multi-step task (at least 5 back-and-forth exchanges)
2. At each step, note if Claude's responses stay consistent with earlier decisions
3. When you notice any drift or repetition, use `/compact` and compare the next response
4. Reflect: did quality improve after compacting?

---

## Exercise: the fresh-session test

Take a task you'd normally do in one long session and deliberately split it:
1. Session 1: implement the first half, commit
2. Start a new session (fresh context)
3. Session 2: implement the second half

Compare the result to how it feels doing everything in one long session. Most people find the two-session approach produces cleaner output.

---

## Key takeaway

Think of context like working memory. Keep it focused. Commit often so you can start fresh without losing work.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 4.

**Next lesson:** [Lesson 5 — Git Workflow](05_git_workflow.md)
