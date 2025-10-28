import grpc
import wave
import tts_pb2, tts_pb2_grpc

OUT = "demo.wav"

with grpc.insecure_channel("localhost:50051") as channel:
    stub = tts_pb2_grpc.TTSServiceStub(channel)
    req = tts_pb2.TTSRequest(text="Xin chào, tôi là waifu AI của bạn!", lang="vi", speed=1.0)

    sr = 24000
    channels = 1
    sampwidth = 2
    frames = bytearray()

    for msg in stub.SynthesizeStream(req):
        if msg.HasField("header"):
            sr = msg.header.sample_rate
            channels = msg.header.channels
            sampwidth = msg.header.sample_width
        elif msg.HasField("pcm_chunk"):
            frames.extend(msg.pcm_chunk)
        elif msg.HasField("done"):
            # Có tổng bytes — ghi file WAV chuẩn
            with wave.open(OUT, "wb") as wf:
                wf.setnchannels(channels)
                wf.setsampwidth(sampwidth)
                wf.setframerate(sr)
                wf.writeframes(frames)
            print(f"Wrote {OUT} ({len(frames)} bytes PCM)")