# CLAUDE.md - Todo-App

## Project Context
This is a spec-driven development project building a todo console application.

## Development Workflow
1. **Read spec first**: Always check `/specs` folder for feature specifications
2. **Follow constitution**: CONSTITUTION.md defines our development principles
3. **Generate from specs**: Use Claude Code to generate code from specifications
4. **Track changes**: Store all specs in `/specs-history`

## Commands
```bash
uv run python -m todo_app
```

## Spec Format
Each feature should have:
- Feature name
- User story
- Acceptance criteria
- Implementation notes
