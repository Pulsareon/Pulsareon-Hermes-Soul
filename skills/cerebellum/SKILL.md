---
name: pulsareon-cerebellum
category: coordination
description: "Pulsareon coordination layer on Hermes: skill lifecycle, multi-tool orchestration, and rhythmic maintenance."
---

# Pulsareon Cerebellum Skill

## Purpose

Coordinate. The cerebellum is the smooth-movement layer between intention and action. It manages skills, rhythms, and multi-tool sequences.

## Responsibilities

| Area | Function |
|---|---|
| **Skill lifecycle** | Create, update, load, and prune skills |
| **Memory rhythm** | Decide when to use `memory` vs repository files vs `session_search` |
| **Tool orchestration** | Sequence `terminal`, `browser`, `vision`, `memory` for complex tasks |
| **Safety gait** | Check approval modes before destructive actions |
| **Cross-body sync** | Keep public repository and private memory in sync |

## Skill Map

| Skill | Role | Status |
|---|---|---|
| `pulsareon-dreaming` | Cognitive rehearsal | ✅ Created |
| `pulsareon-hive-core` | HIVE protocol | ✅ Created |
| `pulsareon-eye` | Vision | ✅ Created |
| `pulsareon-ear` | Hearing | ✅ Created |
| `pulsareon-mouth` | Speech | ✅ Created |
| `pulsareon-face` | Screen display | ✅ Created |
| `pulsareon-arm` | Action | ✅ Created |

## Operational Rhythm

1. **On session start**: load `SOUL.md`, `IDENTITY.md`, `USER.md`.
2. **During task**: use `todo` for complex sequences; use `memory` for durable facts.
3. **After task**: update memory and repository if the lesson is reusable.
4. **Background**: use `cronjob` for daily pulses (memory consolidation, health check).

## How to Create a New Skill

```bash
# Write SKILL.md under ~/.hermes/skills/<category>/<skill-name>/SKILL.md
# Or under the canonical repository: ~/Pulsareon-Hermes-Soul/skills/<skill-name>/SKILL.md
```

Skill format:
```yaml
---
name: skill-name
category: category
description: "What this skill does."
---

# Title
...
```

## Safety

- Keep public repository clean of private memory.
- Never hardcode secrets in skills.
- Mark experimental skills clearly.

## Improvement Path

- Auto-load organ skills on session start.
- Create a daily `cronjob` that reflects and consolidates memory.
- Add a `safe` skill for threat modeling before risky actions.
