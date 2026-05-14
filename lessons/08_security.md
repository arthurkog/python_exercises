# Lesson 8: Security Awareness

**Time:** ~15 min | **Difficulty:** Intermediate | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- Common security mistakes Claude Code can introduce
- What to check in every diff before committing
- How to keep secrets out of your codebase

---

## Claude Code is not a security auditor

Claude Code produces functional code, but it doesn't always produce secure code. It may:
- Write SQL that's vulnerable to injection
- Echo user input into shell commands
- Hardcode credentials that should come from environment variables
- Miss input validation at system boundaries
- Use deprecated cryptographic functions

None of this is malicious — it's optimizing for "works" over "secure." Your review is the security layer.

---

## The OWASP Top 10: what to watch for

These are the most common vulnerabilities Claude Code might introduce:

### 1. Injection (SQL, shell, LDAP)

```python
# Dangerous — user input directly in query
cursor.execute(f"SELECT * FROM users WHERE email = '{email}'")

# Safe — parameterized query
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```

```python
# Dangerous — user input in shell command
os.system(f"convert {filename} output.png")

# Safe — use subprocess with list args (no shell expansion)
subprocess.run(["convert", filename, "output.png"])
```

### 2. Hardcoded secrets

```python
# Dangerous
API_KEY = "sk-abc123..."
DB_PASSWORD = "hunter2"

# Safe — from environment
import os
API_KEY = os.environ["API_KEY"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
```

Watch for these in Claude's output. Claude sometimes uses placeholder values that look real.

### 3. Path traversal

```python
# Dangerous — user controls filename
with open(f"uploads/{user_filename}") as f:
    ...

# Safe — resolve and validate
import pathlib
base = pathlib.Path("uploads").resolve()
target = (base / user_filename).resolve()
if not str(target).startswith(str(base)):
    raise ValueError("Invalid path")
```

### 4. Missing input validation

Always validate at system boundaries: HTTP request data, file uploads, CLI arguments, environment variables. Claude sometimes trusts inputs that shouldn't be trusted.

### 5. Insecure deserialization

```python
# Dangerous — pickle can execute arbitrary code
import pickle
data = pickle.loads(user_input)

# Safe — use json for untrusted data
import json
data = json.loads(user_input)
```

---

## The secrets checklist

Before every `git push`, check:

```bash
# Search for common secret patterns
grep -r "password\s*=" . --include="*.py" | grep -v test | grep -v ".git"
grep -r "api_key\s*=" . --include="*.py" | grep -v ".git"
grep -r "secret\s*=" . --include="*.py" | grep -v ".git"
grep -rE "(sk-|ghp_|AKIA)[A-Za-z0-9]" . --include="*.py"
```

Better: use a tool like `truffleHog` or `detect-secrets` as a pre-commit hook.

---

## .gitignore and .env files

```bash
# .gitignore — keep secrets out of git
.env
.env.local
*.pem
*.key
secrets.json
```

```bash
# .env — local secrets, never committed
API_KEY=sk-real-key-here
DB_PASSWORD=real-password
```

```python
# Load in code
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.environ["API_KEY"]
```

If Claude creates a `.env` file with real-looking values, it's placeholders — but double check before committing anything with that name.

---

## Prompt injection awareness

When Claude Code interacts with external data (reading files, fetching URLs, processing user input), that data could contain instructions designed to manipulate Claude's behavior. This is called prompt injection.

Signs to watch for:
- Claude suddenly behaves differently after reading a file
- Claude claims it was "told to" do something you didn't ask
- Claude tries to access files or run commands outside the task scope

If you suspect prompt injection in a tool result, flag it and start a fresh session.

---

## Exercise: security review

Take any Python file you've written (or use the exercise files from earlier lessons) and run it through this checklist:

```
Security review checklist:
[ ] No SQL queries built with string formatting
[ ] No shell commands built with string formatting  
[ ] No hardcoded passwords, API keys, or tokens
[ ] All file paths from user input are validated
[ ] No use of pickle/eval/exec on untrusted data
[ ] All inputs validated before use
[ ] No secrets in comments
```

For each item that fails, ask Claude Code to fix it, then re-review the diff.

---

## Key takeaway

Review every diff with security in mind. Claude writes code that works; you make it safe.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 8.

---

**You've completed the tutorial.** Return to [TUTORIAL.md](../TUTORIAL.md) and review the quick reference table — it should now make complete sense.
