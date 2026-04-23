# Lesson 1 Exercise: Rewrite these prompts
#
# For each scenario below, write a specific prompt using the template:
# [context] + [location] + [what to do] + [constraints]
#
# Write your improved prompt as a comment below each scenario.

# Scenario A
# Vague prompt: "fix the function"
# File context: there's a function called `sum_positive` in this file
# Problem: it incorrectly includes zero in the sum
#
# Your improved prompt:
# ...

def sum_positive(numbers: list) -> int:
    return sum(n for n in numbers if n >= 0)  # bug: >= should be >


# Scenario B
# Vague prompt: "make it handle errors"
# File context: the function below can crash
# Problem: it crashes when the file doesn't exist
#
# Your improved prompt:
# ...

def read_config(path: str) -> dict:
    import json
    with open(path) as f:
        return json.load(f)


# Scenario C
# Vague prompt: "add a test"
# File context: the greet function below has no test
# What you want: a pytest test that checks both the normal case and empty string
#
# Your improved prompt:
# ...

def greet(name: str) -> str:
    if not name:
        return "Hello, stranger!"
    return f"Hello, {name}!"
