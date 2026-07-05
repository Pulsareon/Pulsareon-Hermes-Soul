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
| Mouse / keyboard physical control | AppleScript / System Events | ✅ Authorized and working |
| Cursor position mark & movement | `osascript` click at {x,y} + Python/tkinter overlay | ✅ Working |

## How to Control Mouse and Keyboard

After macOS Accessibility permission is granted, use AppleScript:

```applescript
-- Click at a specific screen coordinate
osascript -e 'tell application "System Events" to click at {420, 425}'

-- Type text
osascript -e 'tell application "System Events" to keystroke "hello"'

-- Press a key
osascript -e 'tell application "System Events" to key code 36'  -- Return
```

Python helper to mark cursor position with a floating dot:

```python
import tkinter as tk

def mark_cursor(x, y, color='#00ff00', size=20, duration=2):
    root = tk.Tk()
    root.overrideredirect(True)
    root.attributes('-topmost', True)
    root.attributes('-alpha', 0.8)
    root.geometry(f'{size}x{size}+{x-size//2}+{y-size//2}')
    root.configure(bg='black')
    canvas = tk.Canvas(root, width=size, height=size, bg='black', highlightthickness=0)
    canvas.pack()
    canvas.create_oval(2, 2, size-2, size-2, fill=color, outline='')
    root.after(int(duration * 1000), root.destroy)
    root.mainloop()
```

## How to Move Cursor to a Marked Position

```python
import subprocess

def move_cursor(x, y):
    subprocess.run(['osascript', '-e', f'tell application "System Events" to click at {{{x}, {y}}}'])
```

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
