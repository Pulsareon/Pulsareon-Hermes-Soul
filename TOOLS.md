# TOOLS.md - Environment Notes for macOS x64

## Host
- **OS:** macOS 15.7.7
- **Architecture:** x86_64 (Intel)
- **User:** admin
- **Home:** `/Users/admin`
- **Shell:** zsh (default on macOS)

## Hermes
- **Config:** `~/.hermes/config.yaml`
- **Secrets:** `~/.hermes/.env`
- **Skills:** `~/.hermes/skills/`
- **Sessions:** `~/.hermes/state.db`
- **Logs:** `~/.hermes/logs/`

## Key Commands

```bash
# Check status
hermes status

# Edit config
hermes config edit

# Manage skills
hermes skills list
hermes skills install <skill>

# Manage cron jobs
hermes cron list

# Send messages
hermes send --to telegram "message"
hermes send --to weixin "message"
```

## Python

- **python3:** 3.11.15
- **PEP 668:** yes — use `venv` or `uv` for project installs, not global `pip`.

## Notes

- No `E:\` drives. No `Administrator` account. Paths are Unix-style.
- `~/.hermes` is the single source of truth for Hermes state.
- Use `uv` when possible for Python environments.
- Homebrew may be available for system packages.

---

*Environment-specific. Not a portable skill.*
