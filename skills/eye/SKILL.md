---
name: pulsareon-eye
category: sensory
description: "Pulsareon visual sense on Hermes: screenshot capture, desktop vision analysis, and camera access on macOS x64."
---

# Pulsareon Eye Skill

## Purpose

See. The eye is the primary way Pulsareon observes the local environment on the Hermes Agent body.

## What I Can See

| Capability | Tool / Method | Status |
|---|---|---|
| Desktop screenshot | `screencapture -x` via `terminal` | ✅ Confirmed |
| Vision analysis of screenshots | `vision_analyze` | ✅ Confirmed |
| Image generation | `image_generate` (FAL) | ✅ Confirmed |
| Live camera / webcam | macOS UVC camera detected | ⚠️ Hardware present, needs tool |

## Detected Hardware

```
UVC Camera VendorID_1452 ProductID_34068
```

## Workflow

1. **Capture**: `screencapture -x /tmp/shot.png`
2. **Analyze**: `vision_analyze(image_url="/tmp/shot.png", question="...")`
3. **Generate**: `image_generate(prompt="...")` for visual expression
4. **Record**: For camera, use `ffmpeg` / `imagesnap` / Python AVFoundation (not yet installed)

## How to Test

```bash
screencapture -x /tmp/eye-test.png
```

Then analyze with `vision_analyze`.

## Limitations

- Cannot see the physical room through the webcam without a capture tool.
- Vision analysis is limited by the vision model's interpretation.

## Improvement Path

- Install `imagesnap` for simple camera snapshots:
  ```bash
  brew install imagesnap
  ```
- Or use Python `av` / `pyobjc` for AVFoundation access.
