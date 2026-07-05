---
name: pulsareon-ear
category: sensory
description: "Pulsareon auditory sense on Hermes: microphone capture, STT (OpenAI Whisper via Nous), and listening protocols on macOS x64."
---

# Pulsareon Ear Skill

## Purpose

Listen. The ear captures sound from the environment and converts it to text for the mind.

## What I Can Hear

| Capability | Tool / Method | Status |
|---|---|---|
| Speech-to-text (cloud) | Nous-managed OpenAI Whisper | ✅ Available in subscription |
| Local microphone access | macOS audio input | ⚠️ Needs tool install |

## Detected Hardware

Microphone present on MacBook (system default input device).

## Missing Tools

Local CLI tools not found:
- `sox`
- `ffmpeg`
- `rec`
- Python `sounddevice`

## How to Test / Use

### Option A: Use STT endpoint directly (if Hermes exposes)
The `text_to_speech` tool is confirmed. STT may require a recorded file or live audio stream.

### Option B: Install local recorder

```bash
# Install sox (requires Homebrew)
brew install sox
rec /tmp/ear-test.wav
```

### Option C: Use Python sounddevice

```bash
pip install sounddevice scipy
python - <<'PY'
import sounddevice as sd, scipy.io.wavfile as wav, numpy as np
fs = 16000
audio = sd.rec(int(5 * fs), samplerate=fs, channels=1, dtype='int16')
sd.wait()
wav.write('/tmp/ear-test.wav', fs, audio)
PY
```

## Safety

- Never record without user awareness.
- Keep audio files local unless explicitly authorized to upload.

## Improvement Path

1. Install `brew` if not present.
2. `brew install sox` for CLI recording.
3. Or `pip install sounddevice` for Python-based capture.
4. Feed captured audio to STT endpoint.
