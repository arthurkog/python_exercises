# Lesson 1: Writing Clear Prompts

**Time:** ~15 min | **Difficulty:** Beginner | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- Why prompt clarity directly affects code quality
- The anatomy of an effective Claude Code prompt
- Common anti-patterns and how to fix them

---

## The core principle

Claude Code takes your words literally. The more precisely you describe what you want, the less back-and-forth you need.

**Vague prompt:**
```
make the function better
```

**Specific prompt:**
```
The `calculate_discount` function in src/pricing.py returns a float but the
callers in checkout.py expect an int. Change the return type to int by
rounding down, and update the type hint.
```

The specific prompt tells Claude: *which file*, *which function*, *what's wrong*, *what the fix is*, *what else to update*.

---

## Anatomy of a good prompt

```
[context] + [location] + [what to do] + [constraints]
```

| Part | Example |
|------|---------|
| Context | "This is a Django REST API..." |
| Location | "...in `api/views.py`, the `UserView` class..." |
| What to do | "...add input validation for the `email` field..." |
| Constraints | "...using Django's built-in validators, no new dependencies." |

---

## Anti-patterns to avoid

### 1. Asking multiple unrelated things at once
```
# Bad — two unrelated changes, higher chance one goes wrong
Fix the bug in utils.py and also refactor the database module

# Better — separate conversations
[Conversation 1] Fix the off-by-one error in utils.py:line 42
[Conversation 2] Refactor the database module to use context managers
```

### 2. Relying on "you know what I mean"
```
# Bad
make it more pythonic

# Good
Replace the explicit index loop in process_items() with a list
comprehension. Keep the same logic, just change the syntax.
```

### 3. Describing symptoms instead of the goal
```
# Bad
it's crashing

# Good
Running `python main.py --input data.csv` raises a KeyError on line 23
of parser.py. The key 'timestamp' doesn't exist when the CSV has no
header row. Handle the missing key by defaulting to None.
```

### 4. Forgetting to specify what NOT to change
```
# Good additions
- "don't change the public API"
- "keep backward compatibility"
- "leave the tests as-is"
- "don't add new dependencies"
```

---

## Exercise 1: Rewrite these prompts

Open `lessons/exercises/01_prompts.py` and look at each scenario. For each one, rewrite the vague prompt as a specific one using the anatomy template above.

Then: try your rewritten prompts with Claude Code and compare the results.

---

## Exercise 2: The "diff test"

A prompt is good if you can predict roughly what the diff will look like before Claude runs it.

1. Write a prompt for a change you want to make in this repo
2. Before running it, write down what files you expect to change and roughly what
3. Run the prompt, then compare the actual diff to your prediction
4. If surprised, refine the prompt and try again

---

## Key takeaway

If you can't describe the change in one focused paragraph, break it into multiple prompts.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 1.

**Next lesson:** [Lesson 2 — Project Context with CLAUDE.md](02_project_context.md)
