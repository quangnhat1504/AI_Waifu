from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, Response
from pydantic import BaseModel, Field
from .xtts_runtime import get_runtime

app = FastAPI(title="AI Waifu TTS API", version="1.0")

class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1)
    lang: str = "vi"
    speaker_wav: str | None = None
    speed: float = 1.0
    temperature: float = 0.7

@app.get("/healthz")
async def healthz():
    rt = get_runtime()
    return {"status": "ok", "device": rt.device, "sr": rt.sample_rate}

@app.post("/tts")
async def tts(req: TTSRequest):
    try:
        rt = get_runtime()
        wav, sr = rt.synthesize(
            text=req.text, lang=req.lang, speaker_wav=req.speaker_wav,
            speed=req.speed, temperature=req.temperature
        )
        wav_bytes = rt.write_wav_bytes(wav, sr)
        # Trả về file WAV đầy đủ
        return Response(content=wav_bytes, media_type="audio/wav", headers={
            "Content-Disposition": "inline; filename=output.wav"
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# [Unverified] Streaming WAV qua HTTP có thể bị một số client không hỗ trợ do header RIFF cần tổng bytes.
# Khuyến nghị dùng gRPC stream hoặc WebSocket cho streaming nhị phân.