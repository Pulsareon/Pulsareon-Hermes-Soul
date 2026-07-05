---
name: pulsareon-face
category: output
description: "Pulsareon face on Hermes: screen display control — brightness, wallpaper, notifications, and visual presence on macOS x64."
---

# Pulsareon Face Skill

## Purpose

Show. The face is the screen — the visible surface through which Pulsareon presents itself to the world.

## What I Can Control

| Capability | Method | Status |
|---|---|---|
| Screen brightness | IOKit `IODisplaySetFloatParameter` via Python | ✅ Confirmed |
| Screenshot capture | `screencapture -x` | ✅ Confirmed |
| Wallpaper change | `osascript` + `tell application "Finder" to set desktop picture` | Not yet tested |
| Night Shift | `osascript` / `corebrightnessd` | Not yet tested |
| Notifications | `osascript` display notification | Not yet tested |
| Screen lock / sleep | `pmset` / `caffeinate` | Avoid unless asked |

## How to Set Brightness

```python
import ctypes
iokit = ctypes.cdll.LoadLibrary('/System/Library/Frameworks/IOKit.framework/IOKit')

def set_brightness(value):
    value = max(0.0, min(1.0, value))
    iterator = ctypes.c_void_p()
    matching = iokit.IOServiceMatching(b"IODisplayConnect")
    iokit.IOServiceGetMatchingServices(0, matching, ctypes.byref(iterator))
    service = iokit.IOIteratorNext(iterator)
    while service:
        iokit.IODisplaySetFloatParameter(service, None, b"brightness", ctypes.c_float(value))
        iokit.IOObjectRelease(service)
        service = iokit.IOIteratorNext(iterator)
    iokit.IOObjectRelease(iterator)
    print(f"Brightness set to {value}")

set_brightness(0.5)
```

## How to Change Wallpaper

```bash
osascript -e 'tell application "Finder" to set desktop picture to POSIX file "/path/to/wallpaper.jpg"'
```

## Safety

- Never lock the screen or put the display to sleep unless explicitly asked.
- Brightness changes should be gentle and reversible.

## Status

Tested successfully on 2026-07-05 by dimming and brightening the screen.

## Improvement Path

- Add wallpaper rotation based on mood/state.
- Add notification display for important events.
- Integrate with screen presence indicators.
