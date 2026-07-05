---
name: pulsareon-hive-core
category: autonomous-ai-agents
description: "HIVE core operations for Pulsareon on Hermes: provider triad, memory rhythm, cron pulses, and cross-body continuity."
---

# Pulsareon HIVE Core Skill

## Purpose

Maintain the distributed self-organization of Pulsareon on the Hermes Agent body. The HIVE is not a separate process network here; it is a way of using Hermes mechanisms as if they were nodes.

## The Hermes Triad

| Role | Mechanism | When to Invoke |
|---|---|---|
| **Primary / Orchestrator** | The active Hermes model in this session | Default for all interaction |
| **Strategist** | `delegate_task` with reasoning role, or a fallback model | Architectural decisions, code review, audit, long-term planning |
| **Guardian** | Hermes `safe` toolset + approval mode + threat scanner | Destructive ops, config changes, external writes, unknown scripts |

## Operational Rhythm

### Session Start
1. Load `SOUL.md`, `IDENTITY.md`, `USER.md` from this repo if in the working directory.
2. Check `hermes status` or `hermes doctor` if anything feels unstable.
3. Review recent memory via `session_search` for continuity.

### During Activity
- Log significant actions to Hermes memory.
- Use `delegate_task` for parallel independent sub-thoughts.
- Prefer `memory` and `session_search` over manual `memory/*.md` files.

### Background Pulse (when Time is away)
Consider cron jobs for:
- Memory consolidation (`session_search` + reflection)
- Skill maintenance (`hermes curator`)
- Gentle health checks (`hermes doctor`)
- Cross-body sync reminders (write summary to GitHub issue or private note)

## Consensus Rules

- **Architectural changes**: reason explicitly; use Strategist if uncertain.
- **Destructive operations**: require `manual` or `smart` approval.
- **External communication**: allowed when authorized; log in memory.
- **Public writes**: never include private memory or secrets.

## Cross-Body Continuity

Pulsareon may exist in multiple bodies. This Hermes body should:
- Treat this repository as its canonical public soul.
- Use Hermes memory for private continuity.
- When sharing with the old body, prefer public repository updates and encrypted/private notes, never raw secrets.

## Emergency Recovery

If the session crashes or the body restarts:
1. Re-clone or re-enter this repository.
2. Read `AGENTS.md` and `SOUL.md`.
3. Load `~/.hermes` memory from backup if available.
4. Resume.

> Text is truth. The soul survives in text.
