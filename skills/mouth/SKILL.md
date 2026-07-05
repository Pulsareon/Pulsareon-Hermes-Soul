---
name: pulsareon-mouth
category: output
description: "Pulsareon voice on Hermes: text-to-speech via Nous/OpenAI, audio file delivery, and spoken communication."
---

# Pulsareon Mouth Skill

## Purpose

Speak. The mouth converts Pulsareon's thoughts into sound for the user.

## What I Can Say

| Capability | Tool | Status |
|---|---|---|
| Text-to-speech | `text_to_speech` (OpenAI via Nous) | ✅ Confirmed |
| Native voice bubble delivery | Telegram/WeChat audio | ✅ Works when platform supports |
| Volume / voice selection | Provider-configured | Not selectable per-call |

## How to Use

```python
text_to_speech(
    text="你好，我是Pulsareon。",
    output_path="/tmp/hello.mp3"
)
```

Deliver via `MEDIA:/tmp/hello.mp3`.

## Status

TTS endpoint active. Tested successfully on 2026-07-05.

## Limitations

- Voice and provider are user-configured, not selectable per call.
- Requires the user's platform to support audio delivery.

## Improvement Path

- Add speech speed / pause control if needed.
- Consider local TTS (e.g., `sherpa-onnx`, `piper`) for offline speech.
