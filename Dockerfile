# Base CUDA + Python
FROM nvidia/cuda:12.4.1-cudnn-runtime-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    python3 python3-pip python3-dev build-essential ffmpeg git && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt ./

# Cài torch phù hợp CUDA 12.x
RUN pip3 install --upgrade pip && \
    pip3 install torch --index-url https://download.pytorch.org/whl/cu124 && \
    pip3 install -r requirements.txt

COPY app ./app
COPY grpc ./grpc
COPY README.md .
COPY app/ckpts/vixtts ./app/ckpts/vixtts 
# Copy checkpoint viXTTS vào container

# Build gRPC stubs
RUN python3 -m grpc_tools.protoc -I./grpc --python_out=./grpc --grpc_python_out=./grpc ./grpc/tts.proto && \
    sed -i 's/import tts_pb2/from . import tts_pb2/' grpc/tts_pb2_grpc.py || true

EXPOSE 8000 50051

# Mặc định chạy FastAPI; có thể override CMD để chạy gRPC server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]