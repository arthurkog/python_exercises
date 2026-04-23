# Lesson 6: Reading Before Editing

**Time:** ~15 min | **Difficulty:** Intermediate | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- Why Claude reads files before editing them
- How to direct Claude to the right parts of large files
- How to avoid phantom edits and wrong-file mistakes

---

## The read-before-edit rule

Claude Code's Edit tool requires a file to be read before it can be modified. This is intentional — edits are based on exact string matching against the file's current content. If Claude tries to edit without reading, the edit will fail.

In practice this means:
- Claude will read a file when you ask it to change something in that file
- If you ask about multiple files, Claude reads all of them
- The file content is added to context — large files consume significant context

---

## Directing Claude to the right location

For large files, don't ask Claude to "look at the file" — tell it where to look:

```
# Vague (forces Claude to read the whole file)
Look at models.py and find where User is defined

# Specific (Claude reads only what it needs)
Read models.py starting at line 45 where the User class is defined,
then add a `display_name` property that returns first_name + last_name
```

You can also grep first to find the line number:
```bash
grep -n "class User" models.py
# Output: 45:class User(BaseModel):
```

Then give Claude the line number directly.

---

## Large files: the chunked reading pattern

For files over ~500 lines, ask Claude to read in sections:

```
Read lines 1-100 of large_module.py to understand the imports and
class structure, then tell me where the parse_records function is.
```

Once Claude confirms the location, ask for the targeted read and edit:
```
Now read lines 280-340 where parse_records is defined, and add
error handling for empty input.
```

This keeps file content from overwhelming the context window.

---

## Multi-file changes: order matters

When a change spans multiple files, specify the order you want them read and edited. Claude is more reliable when you give it one file at a time:

```
# One approach: all at once (more context, riskier)
Update the User model in models.py and its test in tests/test_models.py

# Better approach: staged
First update the User model in models.py.
[review + commit]
Now update the test in tests/test_models.py to match the new model.
```

---

## Avoiding wrong-file edits

Claude occasionally edits the wrong file when multiple files have similar names or when the conversation is long. Prevent this by:

1. **Using full paths:** `src/utils/parser.py` not just `parser.py`
2. **Confirming before editing:** "Which file are you about to modify?"
3. **Reviewing `git diff --stat`** before looking at line-level changes — it shows exactly which files were touched

---

## The "show me the current state" pattern

Before asking for a change, ask Claude to show you what's there now:

```
Show me the current implementation of the validate_email function in
src/validators.py, then we'll modify it.
```

This ensures Claude is working from the actual current code, not a stale memory of it. It's especially useful if:
- You've made manual edits since Claude last saw the file
- You're in a long session where the file may have drifted from what's in context

---

## Exercise: targeted edits

1. Create a file `lessons/exercises/06_sample.py` with the content below
2. Ask Claude to make a specific change to only one function
3. Verify with `git diff` that ONLY that function changed

```python
def greet(name: str) -> str:
    return "Hello " + name

def farewell(name: str) -> str:
    return "Goodbye " + name

def shout(message: str) -> str:
    return message.upper()
```

Try this prompt:
```
In lessons/exercises/06_sample.py, change greet() to use an f-string
instead of string concatenation. Don't change any other functions.
```

Check the diff — only `greet` should change.

---

## Key takeaway

Point Claude at the exact location you want changed. The more specific your file + line reference, the more surgical the edit.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 6.

**Next lesson:** [Lesson 7 — Testing and Feedback Loops](07_testing_feedback.md)
