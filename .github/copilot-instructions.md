# AI Waifu TTS - AI Agent Instructions

This document provides essential context for AI coding agents working in the ai-waifu-tts codebase.

## Project Overview

A text-to-speech (TTS) system for generating anime character (waifu) voices using XTTS-v2 or viXTTS technology. The project provides both REST and gRPC APIs for audio synthesis, with GPU acceleration support.

Key Features:
- REST API for complete WAV file generation
- gRPC streaming for real-time audio chunks
- Voice cloning using reference audio
- GPU acceleration with CUDA support
- Docker containerization

## Architecture

### Core Components

1. **Model Runtime (`app/xtts_runtime.py`)**:
   - PyTorch + Coqui TTS (XTTS-v2) integration
   - Supports both pre-trained and fine-tuned models
   - Singleton pattern for model instance management
   - Float32 to PCM16 audio conversion

2. **API Layer**:
   - REST: FastAPI for complete WAV file delivery
   - gRPC: Streaming interface for real-time audio chunks
   - Both share common runtime for synthesis

3. **Configuration (`app/settings.py`)**:
   - Environment-based settings via pydantic
   - Model selection and device configuration
   - Audio parameters (sample rate, etc.)

### Key Implementation Details

1. **Audio Processing**:
   - Sample rate: 24kHz mono
   - Format: PCM 16-bit for audio chunks
   - WAV file structure consideration for streaming

2. **GPU Integration**:
   - CUDA 12.x support through nvidia-container-toolkit
   - PyTorch GPU acceleration
   - Memory management for inference

## Development Workflow

### Local Development

1. Environment Setup:
```bash
pip install torch --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
python -m grpc_tools.protoc -Igrpc --python_out=grpc --grpc_python_out=grpc grpc/tts.proto
```

2. Running Services:
```bash
# REST API
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# gRPC Server
python grpc/server.py
```

### Docker Deployment

```bash
docker build -t ai-waifu-tts:latest .
docker run --gpus all -p 8000:8000 --env DEVICE=cuda ai-waifu-tts:latest
```

## Conventions & Patterns

1. **Error Handling**:
   - HTTP exceptions with detailed error messages
   - gRPC status codes for streaming errors
   - Model API compatibility checks

2. **Configuration**:
   - Use `.env` for environment configuration
   - Settings class with type validation
   - CUDA availability checks

3. **Code Organization**:
   - Modular separation of concerns
   - Singleton pattern for model management
   - Clear separation between REST and gRPC interfaces

4. **Performance Considerations**:
   - Stream chunks of ~40ms for gRPC
   - GPU memory management
   - Optional caching for repeated requests

## Integration Points

1. **Model Integration**:
   - XTTS-v2 direct integration
   - Support for viXTTS fine-tuned models
   - Voice cloning through reference audio

2. **Client Integration**:
   - REST: Standard HTTP clients
   - gRPC: Generated client stubs
   - WebSocket considerations for browser streaming

## Common Issues & Solutions

1. **CUDA Compatibility**:
   - Match PyTorch version with CUDA driver
   - Check GPU memory allocation
   - Monitor inference latency

2. **Audio Streaming**:
   - WAV header requirements for total size
   - Proper chunking for real-time playback
   - Client-side buffer management

## Getting Help

1. Check `README.md` for quick setup
2. Review `.env.example` for configuration
3. Monitor logs for performance metrics
4. Check GitHub issues for known problems

---
Last updated: 2025-10-27