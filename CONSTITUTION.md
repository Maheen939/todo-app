# Constitution for Todo-App Development

## Core Principles
1. **Spec-Driven Development**: All features start with a written specification
2. **Agentic Workflow**: Write spec → Generate plan → Break into tasks → Implement via Claude Code
3. **Clean Code**: Follow PEP 8, meaningful naming, single responsibility principle
4. **No Boilerplate**: Use Claude Code for generation, avoid repetitive code

## Development Workflow
1. Create specification in `/specs` folder
2. Generate implementation plan
3. Break into atomic tasks
4. Implement using Claude Code prompts
5. Store all specs in `/specs-history` for audit trail

## Code Standards
- Python 3.13+
- Type hints for all functions
- Docstrings for public APIs
- Modular architecture in `/src` folder
- Console app in `__main__.py`
