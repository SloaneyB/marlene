"""Configuration management for Marlene smart home assistant."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Per-installation (from .env)
    porcupine_access_key: str
    deepgram_api_key: str
    voicemonkey_api_token: str
    smart_home_devices: str = ""

    # Voice agent settings
    llm_model: str = "claude-3-5-haiku-latest"
    stt_model: str = "flux-general-en"
    tts_voice: str = "aura-2-aurora-en"
    agent_language: str = "en"
    agent_greeting: str = "What up?"
    inactivity_timeout: int = 10

    # Porcupine settings
    porcupine_sensitivity: float = 0.5
    porcupine_keyword_file_path: str = "./backend/porcupine_config/hey-marlene_mac.ppn"

    # Audio settings
    audio_output_rate: int = 16000
    prefer_usb_audio: bool = True

    # Logging
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


# Global settings instance
settings = Settings()
