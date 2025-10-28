from pydantic import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    MODEL_NAME: str = "app/ckpts/vixtts"  # Đường dẫn tới checkpoint viXTTS
    MODEL_LOCAL_DIR: str = "app/ckpts/vixtts"  # Đường dẫn local
    USE_LOCAL: bool = True  # Sử dụng checkpoint local

    SAMPLE_RATE: int = 24000
    SPEAKER_REF: str = "app/speakers/default_ref.wav"  # tuỳ chọn cloning
    DEVICE: str = "cuda"  # "cuda" hoặc "cpu" (dành cho debug)

    class Config:
        env_file = ".env"

settings = Settings()