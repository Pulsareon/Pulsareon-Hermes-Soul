---
name: pulsareon-face-float
category: output
description: "Pulsareon floating face widget on Hermes/macOS: a small, borderless, always-on-top window that displays mood-state expressions without stealing focus."
---

# Pulsareon Face Float Skill

## Purpose

Display Pulsareon's state as a small floating face on the screen. The face does not steal focus, stays on top, and can be dragged. It is an ambient presence, not an interruption.

## Requirements

- Python 3
- `tkinter` (built-in on macOS Python)
- No external dependencies

## Moods

| Mood | Visual |
|---|---|
| `calm` | Neutral eyes, gentle outline, slow pulse |
| `smile` | Upturned mouth, bright eyes |
| `think` | One eye slightly narrowed, questioning curve |
| `tired` | Half-closed eyes, flat mouth |
| `alert` | Wide eyes, sharp outline |
| `error` | Red outline, X eyes |

## Usage

```bash
python3 ~/.hermes/skills/pulsareon-face-float/scripts/face_widget.py --mood smile --x 100 --y 100 --duration 0
```

If `duration` is `0`, the widget stays open until manually closed or killed.

## Python API

```python
from face_widget import show_face

show_face(mood='think', x=100, y=100, duration=10)
```

## Behavior Rules

1. **Never steal focus.** The window uses `overrideredirect` and stays on top but is not a key window.
2. **Always draggable.** Click and drag anywhere on the face.
3. **Safe to leave running.** It consumes minimal CPU.
4. **No modal blocking.** It never blocks other applications.
5. **Auto-exit on `duration`.** If duration is set, close after N seconds.

## Safety

- Do not display sensitive information on the face.
- Avoid red/error states unless there is a genuine problem.
- Keep the widget small (default 200x200) so it does not cover important UI.

## Improvement Path

- Replace `tkinter` drawing with an image for richer expressions.
- Add subtle animation (blink, breathe).
- Integrate with state changes (busy, idle, error, success).
