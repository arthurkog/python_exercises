# python_exercises

A self-paced Claude Code best practices tutorial. Contains lesson files and Python exercises.

## Structure
- `TUTORIAL.md` — main index and progress tracker
- `lessons/` — one markdown file per lesson
- `lessons/exercises/` — Python files for hands-on exercises

## Testing
Run all tests: `pytest lessons/exercises/ -v`
Run a single test file: `pytest lessons/exercises/test_<name>.py -v`

## Conventions
- Python 3.11+
- Type hints on all function signatures
- pytest for all tests
- No external dependencies beyond pytest and standard library (unless a lesson specifically introduces one)

## Notes
This is a tutorial repo. Exercise files are intentionally incomplete or buggy — that's the point. Do not "fix" exercise files unless a lesson explicitly asks for it.
