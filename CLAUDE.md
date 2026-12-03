@AGENTS.md

# Claude Code adapter

- `.agents/skills/` is the only semantic Skill authority. 首版包含 9 个 leaf Skill；`.claude/skills/` contains flat discovery entries only; never edit Skill content through the adapter path.
- `.claude/settings.json` and `.codex/hooks.json` both call `scripts/agent_guard.py`; Markdown guards explain policy but do not replace executable enforcement.
- On Windows, prefer `python "${CLAUDE_PROJECT_DIR}/scripts/agent_guard.py"` and verify the Hook is actually loaded and trusted in the client. A config file existing does not prove the gate is active.
- User-level instructions and auto memory are non-authoritative context. Recheck mutable facts against the current checkout before reporting or writing.
