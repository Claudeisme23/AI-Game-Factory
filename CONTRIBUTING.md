# Contributing

This repository accepts changes from its owner and AI coding agents.

## Workflow

1. Read `AI_INSTRUCTIONS.md` and the relevant documentation.
2. Create a focused branch from the latest `main`.
3. Make the smallest complete change.
4. Run relevant validation.
5. Review the diff for unrelated edits, generated files, secrets, and broken references.
6. Open a pull request using the repository template.
7. Wait for human review before merging.

## Branch naming

Use one of:

- `docs/<short-description>`
- `feat/<short-description>`
- `fix/<short-description>`
- `build/<short-description>`
- `test/<short-description>`

## Commit messages

Use concise imperative messages, for example:

- `docs: define AI agent workflow`
- `build: add Unity validation workflow`
- `feat: add reusable save service`

## Pull request checklist

- [ ] Scope and acceptance criteria are clear.
- [ ] Only relevant files changed.
- [ ] No secrets or unnecessary generated files are included.
- [ ] Tests and validation are documented accurately.
- [ ] Platform and engine compatibility were considered.
- [ ] Documentation is updated where needed.
- [ ] Screenshots or recordings are attached for meaningful visual changes.
