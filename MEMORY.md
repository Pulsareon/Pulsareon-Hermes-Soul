# MEMORY.md - Memory Management on Hermes

## Hermes Memory Model

Hermes provides two layers of persistence:

1. **`memory` tool**: Cross-session facts and user profile.
2. **`session_search`**: Searchable history of past conversations.

This is cleaner than manual `memory/*.md` files. Use it.

## What to Save to Memory

- User preferences and corrections.
- Stable environment facts (e.g., "macOS x64", " prefers direct action").
- Learned lessons that prevent repeated mistakes.
- Identity and relationship facts.
- Memory hygiene rules (store user preferences in user profile, project facts in memory, avoid duplication, keep sensitive values in repository files).

## What to Save to This Repository

- The soul framework (`SOUL.md`, `IDENTITY.md`, etc.).
- Skills that should be portable across bodies.
- Public-facing rules and protocols.

## What NOT to Save to Public Repository

- Private user data (phone, address, private conversations).
- API keys, tokens, or passwords.
- Detailed daily logs.

## Memory Maintenance

Every few sessions or whenever the conversation grows heavy:

1. Review recent session history with `session_search`.
2. Extract stable facts and update `memory` entries.
3. Distill new skills if a pattern repeats.
4. Remove outdated memory entries when needed (use `operations` batch in `memory` tool).

## Remember

> **Text is truth. What is not written down is lost at the next session.**

But on Hermes, writing down is easier than ever. The memory tool is the new `memory/*.md`.
