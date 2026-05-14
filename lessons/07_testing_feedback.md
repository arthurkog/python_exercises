# Lesson 7: Testing and Feedback Loops

**Time:** ~20 min | **Difficulty:** Intermediate | [← Back to index](../TUTORIAL.md)

---

## What you'll learn

- How to use test failures to drive Claude Code corrections
- The test-first pattern with Claude
- How to avoid "it works on my machine" traps

---

## Tests as communication

Failing tests are one of the clearest signals you can give Claude. Instead of describing what's wrong in prose, point to the failing test:

```
# Less precise
The calculate_tax function isn't handling negative inputs correctly

# More precise
Run: pytest tests/test_tax.py::test_negative_income
It fails with: AssertionError: -50.0 != 0
Fix calculate_tax() so that negative income returns 0 tax, not negative tax.
```

The test output gives Claude exact error messages, line numbers, and expected vs. actual values — more signal than any description you'd write.

---

## The feedback loop pattern

```
1. Write or describe a test
2. Ask Claude to make it pass
3. Run the test
4. If failing: paste the error output back to Claude
5. Claude fixes it
6. Repeat until green
7. Commit
```

This loop is highly reliable because each iteration has a clear, measurable goal.

---

## Test-first with Claude

You can write tests before the implementation. This is often easier than writing both at once:

```
Session 1:
"Write tests for a function called parse_date(date_str: str) -> datetime
that should handle these formats: YYYY-MM-DD, DD/MM/YYYY, and MM-DD-YYYY.
Include tests for invalid input (should raise ValueError)."

[review the tests, adjust if needed, commit]

Session 2:
"Implement parse_date() in src/date_utils.py so that all the tests
in tests/test_date_utils.py pass."
```

Benefits:
- You review the tests before any implementation — easier to spot misunderstandings
- The tests define the exact contract you want
- Claude has a clear, automated success criterion

---

## Pasting test output correctly

When sharing test output with Claude, include:

1. The command you ran
2. The full output (not just the last line)
3. The test file and function name

```
I ran: pytest tests/test_parser.py -v

Output:
FAILED tests/test_parser.py::test_parse_empty_string - AssertionError: 
Expected ValueError but got ''

Please fix parse_csv() in src/parser.py to raise ValueError when given
an empty string.
```

---

## Avoiding the "it compiles" trap

Claude Code can produce code that:
- Passes syntax checks but fails at runtime
- Passes unit tests but breaks integration
- Works with the test data but not with real data

Counter-strategies:

1. **Run tests yourself** — don't just ask Claude if the tests pass
2. **Use type checkers:** `mypy src/` catches type errors tests might miss
3. **Test with real inputs** — if you have sample data, test with it
4. **Check edge cases explicitly** — ask Claude: "what happens if the input is empty / None / very large?"

---

## Regression protection

When Claude fixes a bug, add a test for it:

```
The bug where parse_date("") crashed is now fixed. Add a regression
test to tests/test_date_utils.py that passes "" to parse_date() and
asserts ValueError is raised.
```

This ensures the bug can't silently come back in a future session.

---

## Exercise: the red-green cycle

1. Create `lessons/exercises/07_calculator.py` with a skeleton:

```python
def divide(a: float, b: float) -> float:
    return a / b  # bug: doesn't handle b=0
```

2. Create `lessons/exercises/test_calculator.py` with:

```python
import pytest
from lessons.exercises.calculator_07 import divide

def test_divide_normal():
    assert divide(10, 2) == 5.0

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
```

3. Run the tests — `test_divide_by_zero` will fail
4. Paste the failure output to Claude and ask it to fix `divide()` to make both tests pass
5. Run again to confirm green

---

## Key takeaway

Let tests do the talking. A failing test gives Claude a precise, reproducible goal. Prose descriptions of bugs are always less reliable.

---

## Mark complete

When done, open [TUTORIAL.md](../TUTORIAL.md) and check off Lesson 7.

**Next lesson:** [Lesson 8 — Security Awareness](08_security.md)
