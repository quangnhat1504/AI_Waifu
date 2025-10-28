from pydantic import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    MODEL_NAME: str = "tts_models/multilingual/multi-dataset/xtts_v2"  # hoặc đường dẫn ckpt viXTTS
    MODEL_LOCAL_DIR: str = "app/ckpts/vixtts"  # nếu dùng checkpoint local
    USE_LOCAL: bool = False                    # True nếu muốn load từ local dir

    SAMPLE_RATE: int = 24000
    SPEAKER_REF: str = "app/speakers/default_ref.wav"  # tuỳ chọn cloning
    DEVICE: str = "cuda"  # "cuda" hoặc "cpu" (dành cho debug)

    class Config:
        env_file = ".env"

settings = Settings()