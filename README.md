# AI Waifu TTS

A text-to-speech system designed for generating anime character (waifu) voices using XTTS technology.

## Features

- REST API for basic TTS functionality
- gRPC streaming support for real-time audio generation
- Voice cloning capability using reference audio
- Support for custom model checkpoints
- Docker deployment ready

## Directory Structure

```
ai-waifu-tts/
├─ app/
│  ├─ main.py           # FastAPI (REST) — /tts (WAV file), /healthz
│  ├─ xtts_runtime.py   # Load model + synthesis helpers
│  ├─ settings.py       # ENV & configuration
│  ├─ speakers/
│  │  └─ default_ref.wav  # (optional) reference audio for voice cloning
│  └─ ckpts/
│     └─ vixtts/         # (optional) fine-tuned checkpoint folder
├─ grpc/
│  ├─ tts.proto         # gRPC service definition
│  ├─ server.py         # gRPC server → calls xtts_runtime
│  └─ client_demo.py    # Demo client: receives stream → writes .wav
├─ requirements.txt
├─ Dockerfile
└─ README.md
```

## Setup

1. Install requirements:
```bash
pip install -r requirements.txt
```

2. (Optional) Add reference audio to `app/speakers/`
3. Add model checkpoints to `app/ckpts/vixtts/` (required for viXTTS)

## Running the Services

### REST API
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### gRPC Server
```bash
python grpc/server.py
```

### Docker
```bash
docker build -t ai-waifu-tts .
docker run -p 8000:8000 -p 50051:50051 ai-waifu-tts
```

## API Documentation

### REST API
- POST `/tts` - Generate WAV audio from text
- GET `/healthz` - Health check endpoint

### gRPC
See `grpc/tts.proto` for service definition

## License

[Add your license information here]