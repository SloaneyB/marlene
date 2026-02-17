from .prompts import PROMPT
from datetime import datetime
from .functions import FUNCTION_DEFINITIONS
from ..audio_manager import AudioManager
from ..config import settings


def build_settings() -> dict:
    """Build the Deepgram agent settings payload.

    Detects the microphone sample rate at call time (not import time)
    so that importing this module has no side effects.
    """
    audio_manager = AudioManager()
    device_index = audio_manager.get_device_index()
    user_audio_sample_rate = audio_manager.get_device_sample_rate(device_index)

    audio_settings = {
        "input": {
            "encoding": "linear16",
            "sample_rate": user_audio_sample_rate,
        },
        "output": {
            "encoding": "linear16",
            "sample_rate": settings.audio_output_rate,
            "container": "none",
        },
    }

    listen_settings = {
        "provider": {
            "type": "deepgram",
            "model": settings.stt_model,
        }
    }

    think_settings = {
        "provider": {
            "type": "anthropic",
            "model": settings.llm_model,
        },
        "prompt": PROMPT.format(
            current_date=datetime.now().strftime("%A, %B %d, %Y")
        ),
        "functions": FUNCTION_DEFINITIONS,
    }

    speak_settings = {
        "provider": {
            "type": "deepgram",
            "model": settings.tts_voice,
        }
    }

    agent_settings = {
        "language": settings.agent_language,
        "listen": listen_settings,
        "think": think_settings,
        "speak": speak_settings,
        "greeting": settings.agent_greeting,
    }

    return {"type": "Settings", "audio": audio_settings, "agent": agent_settings}
