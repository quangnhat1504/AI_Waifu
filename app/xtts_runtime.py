import torch
import numpy as np
import soundfile as sf
from pathlib import Path
from typing import Optional, Tuple
from .settings import settings

# [Inference] Tốc độ/độ trễ phụ thuộc GPU, độ dài text, cấu hình giọng.

class XTTSRuntime:
    def __init__(self):
        self.device = settings.DEVICE if torch.cuda.is_available() else "cpu"
        # Load model XTTS-v2. Nếu có viXTTS local, đặt USE_LOCAL=True và MODEL_LOCAL_DIR tới ckpt.
        if settings.USE_LOCAL:
            from TTS.tts.models.xtts import Xtts
            from TTS.utils.manage import ModelManager
            # [Inference] Ví dụ: load từ local nếu đã export checkpoint đầy đủ.
            self.model = Xtts.init_from_config(settings.MODEL_LOCAL_DIR)
            self.model.load_checkpoint(settings.MODEL_LOCAL_DIR, use_deepspeed=False)
        else:
            from TTS.api import TTS
            self.model = TTS(settings.MODEL_NAME)
        self.model.to(self.device)
        self.sample_rate = settings.SAMPLE_RATE

    def synthesize(
        self,
        text: str,
        lang: str = "vi",
        speaker_wav: Optional[str] = None,
        speed: float = 1.0,
        temperature: float = 0.7,
    ) -> Tuple[np.ndarray, int]:
        """Sinh audio từ text. Trả về (waveform_float32, sample_rate).
        [Inference] Các tham số có thể thay đổi theo phiên bản model.
        """
        spk = speaker_wav or (settings.SPEAKER_REF if Path(settings.SPEAKER_REF).exists() else None)

        if hasattr(self.model, "tts_to_file"):
            # API của coqui TTS (TTS==0.22.0) hỗ trợ tts() trả numpy.
            wav = self.model.tts(
                text=text,
                speaker_wav=spk,
                language=lang,
                speed=speed,
                temperature=temperature,
            )
        else:
            raise RuntimeError("Model API thay đổi — cần điều chỉnh code.")

        # Đảm bảo float32, 1-D
        wav = np.asarray(wav, dtype=np.float32).flatten()
        return wav, self.sample_rate

    @staticmethod
    def write_wav_bytes(wav: np.ndarray, sample_rate: int) -> bytes:
        import io
        buf = io.BytesIO()
        sf.write(buf, wav, samplerate=sample_rate, format="WAV", subtype="PCM_16")
        return buf.getvalue()

runtime = None

def get_runtime() -> XTTSRuntime:
    global runtime
    if runtime is None:
        runtime = XTTSRuntime()
    return runtime