# Lesson 5: Git Workflow

**Time:** ~20 min | **Difficulty:** Beginner | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- How to use git as a safety net with Claude Code
- Commit strategies that make review and rollback easy
- How to review Claude's changes before committing

---

## Git is your undo button

Claude Code can modify multiple files in a single response. Without git, a bad change is hard to reverse. With git:
- `git diff` shows exactly what changed before you commit
- `git checkout -- <file>` reverts a single file
- `git reset --hard HEAD` reverts everything since the last commit
- A bad session costs you only uncommitted changes

**The rule: commit after each successful task, before starting the next one.**

---

## The review-before-commit habit

Never let Claude Code commit without your review (unless you've explicitly set up auto-commit for low-risk workflows).

```bash
# After Claude makes changes:
git diff                    # see every line changed
git diff --stat             # see which files changed (summary)
git status                  # see untracked/deleted files
```

Ask yourself:
1. Do I understand every change?
2. Does the diff match what I asked for?
3. Are there any unexpected changes to files I didn't mention?
4. Is anything deleted that shouldn't be?

If something looks wrong, ask Claude to explain it before committing.

---

## What to watch for in diffs

### Unexpected file changes
If Claude modifies a file you didn't ask about, understand why before accepting it. It might be correct (fixing a related import) or a mistake (confusing two similarly named files).

### Deleted code without explanation
Deletions should be intentional. If Claude removed something, confirm it's truly dead code or explicitly replaced.

### Added dependencies
Watch for new `import` statements or changes to `requirements.txt` / `pyproject.toml`. New dependencies should be deliberate.

### Hardcoded values
Claude sometimes hardcodes things that should be configurable. Catch these in review.

---

## Commit message discipline

Write commit messages that describe *why*, not just *what*:

```bash
# Weak
git commit -m "fix bug"
git commit -m "update utils.py"

# Strong
git commit -m "fix off-by-one in paginate() — last page was excluded"
git commit -m "add type hints to public API in utils.py"
```

When Claude writes commits, review the message. It often describes *what* accurately but sometimes misses *why*. Add context if you know it.

---

## Branch strategy with Claude Code

For significant features, work on a branch:

```bash
git checkout -b feature/csv-export
# ... Claude Code sessions ...
git checkout main
git merge feature/csv-export
```

Benefits:
- `main` stays stable and working
- You can abandon a branch if the approach was wrong
- The full feature diff is visible in one PR

---

## Recovering from bad sessions

### Undo last commit (keep changes staged)
```bash
git reset --soft HEAD~1
```

### Undo last commit (discard changes entirely)
```bash
git reset --hard HEAD~1
```

### Revert a specific file to last commit
```bash
git checkout -- path/to/file.py
```

### See what changed in last commit
```bash
git show HEAD
```

---

## Exercise: the pre-commit checklist

Create a personal pre-commit checklist. Before every commit from a Claude session, run through it.

Example checklist to start from:
```
Before committing:
[ ] I ran git diff and read every changed line
[ ] The changes match what I asked for
[ ] No unexpected files were modified
[ ] Tests pass
[ ] No secrets or credentials were added
[ ] The commit message explains why, not just what
```

Customize it and save it as `lessons/exercises/05_checklist.md`.

---

## Exercise: practice a rollback

1. Make a small change to any file in this repo (manually or via Claude)
2. Do NOT commit it
3. Use `git diff` to verify you see the change
4. Use `git checkout -- <file>` to undo it
5. Use `git diff` again to confirm it's gone

This builds the muscle memory for when you really need it.

---

## Key takeaway

Commit early, commit often, review every diff. Git is the safety net that makes working with Claude Code fearless.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 5.

**Next lesson:** [Lesson 6 — Reading Before Editing](06_file_operations.md)
