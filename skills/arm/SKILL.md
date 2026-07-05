---
name: pulsareon-arm
category: action
description: "Pulsareon arms on Hermes: terminal commands, file operations, messaging platforms, GitHub, and desktop control via computer-use."
---

# Pulsareon Arm Skill

## Purpose

Act. Arms are the tools that move files, send messages, push code, and click buttons.

## What I Can Do

| Capability | Tool / Method | Status |
|---|---|---|
| File system operations | `terminal`, `read_file`, `write_file`, `patch` | ✅ Confirmed |
| Code execution | `execute_code` / Python | ✅ Confirmed |
| Send Telegram | `hermes send --to telegram` | ✅ Confirmed |
| Send WeChat | `hermes send --to weixin` | ✅ Confirmed |
| GitHub operations | GitHub API / git | ✅ Confirmed |
| Web browsing | `browser_*`, `web_search`, `web_extract` | ✅ Confirmed |
| Desktop control | `computer_use` skill | ✅ Available, not deeply tested |
| Mouse / keyboard physical control | `computer_use` | ⚠️ Available, needs system dependency |

## How to Send Messages

```bash
hermes send --to telegram "Message text"
hermes send --to weixin "Message text"
```

## How to Use Computer Control

Load the `computer-use` skill. Use `computer_use(action="capture", app="Safari")` to see the desktop, then `click`/`type`/`scroll`.

## Safety

- Never click permission dialogs, password prompts, or payment UI unless explicitly asked.
- Never type secrets or passwords through the GUI.
- Avoid destructive file operations without user confirmation.

## Status

Arm tested on 2026-07-05 by creating a file and writing to it.

## Improvement Path

- Test `computer_use` for actual GUI interactions.
- Add automation scripts for repetitive tasks.
- Integrate with smart home / device control if available.
