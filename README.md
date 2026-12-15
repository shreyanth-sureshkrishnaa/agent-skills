# Agent Skills

A collection of reusable skills for AI coding agents.

## Structure

Each skill resides in its own top-level directory and follows a standard layout:

```text
<skill-name>/
├── SKILL.md        # Core instructions, triggers, and workflow
├── references/     # Optional supporting documentation
├── schemas/        # Optional validation or output schemas
└── examples/       # Optional usage examples
```

## Usage

Copy or symlink any skill directory into your agent's skills directory (for example, `~/.agents/skills/` or a project-level `.agents/skills/` folder), or reference its `SKILL.md` directly in your agent configuration.
