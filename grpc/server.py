import os
import grpc
import numpy as np
import soundfile as sf
from concurrent import futures
from pathlib import Path
from typing import Iterator

import tts_pb2, tts_pb2_grpc

import sys
sys.path.append(str(Path(__file__).resolve().parent.parent / "app"))
from xtts_runtime import get_runtime

FRAME_MS = 40  # chunk ~40ms

class TTSService(tts_pb2_grpc.TTSServiceServicer):
    def SynthesizeStream(self, request, context) -> Iterator[tts_pb2.TTSChunk]:
        rt = get_runtime()
        wav, sr = rt.synthesize(
            text=request.text,
            lang=request.lang or "vi",
            speaker_wav=request.speaker_wav or None,
            speed=request.speed or 1.0,
            temperature=request.temperature or 0.7,
        )
        # Chuẩn bị PCM16
        pcm16 = np.clip(wav, -1.0, 1.0)
        pcm16 = (pcm16 * 32767.0).astype(np.int16).tobytes()

        # Gửi header trước
        yield tts_pb2.TTSChunk(header=tts_pb2.WavHeader(
            sample_rate=sr, channels=1, sample_width=2
        ))

        # Stream từng chunk
        frame_len = int(sr * (FRAME_MS / 1000.0))
        total = len(pcm16)
        step = frame_len * 2  # 2 bytes/sample (mono 16-bit)
        for i in range(0, total, step):
            chunk = pcm16[i:i+step]
            yield tts_pb2.TTSChunk(pcm_chunk=chunk)

        # Thông báo kết thúc + tổng bytes PCM
        yield tts_pb2.TTSChunk(done=tts_pb2.Done(total_pcm_bytes=total))


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=2))
    tts_pb2_grpc.add_TTSServiceServicer_to_server(TTSService(), server)
    server.add_insecure_port("0.0.0.0:50051")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()