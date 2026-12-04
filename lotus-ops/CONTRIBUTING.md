# How we work in this repo

1. One ticket, one branch: `fix/TICKET-101-short-name` or `feat/TICKET-102-short-name`.
2. Write or change a test first, so that it fails for the right reason. Then fix the code.
3. All tests pass before a pull request: `python -m unittest discover -s tests`
4. Never edit `config/production.json` or `.env`. Changes to them go through the change process.
5. No new dependencies without asking. The sync uses the standard library only.
6. No pushes to `main`. Open a pull request.
7. Every pull request description has these headings: Summary, Root cause, What changed, How it was tested, Risks and rollback, Not done.
