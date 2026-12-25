
import os
from pathlib import Path

from dotenv import load_dotenv


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env", override=True)


PROVIDERS = {
    "Google Gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY"),
        "models": {
            "Gemini 4 Hydrogen": "gemini-4-hydrogen",
            "Gemini Helium": "gemini-helium",
            "Gemini 3.8 Flash": "gemini-3.8-flash",
            "Gemini 3.5 Flash Lite": "gemini-3.5-flash-lite",
        },
    },

    "OpenRouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "models": {
            "Free Model Router": "openrouter/free",
            "Gemma 4 26B": "google/gemma-4-26b-a4b-it:free",
            "Nemotron 3.5 Lightning": "nvidia/nemotron-3.5-lightning:free",
            "Liquid LFM 3.1": "liquid/lfm-3-1.7b:free",
            "Particle AI": "particle-ai/particle-1:free",
        },
    },

    "Ollama": {
        "base_url": "http://localhost:11434/v1",
        "api_key": "ollama",
        "models": {
            "DeepSeek R1 1.5B": "deepseek-r1:1.5b",
            "Llama 3.2": "llama3.2:latest",
        },
    },
}


def get_provider_names():
    return list(PROVIDERS.keys())


def get_model_names(provider: str):
    return list(PROVIDERS[provider]["models"].keys())


def get_provider_settings(provider: str, model_name: str):

    if provider not in PROVIDERS:
        raise ValueError(f"Unknown provider: {provider}")

    settings = PROVIDERS[provider]

    if model_name not in settings["models"]:
        raise ValueError(f"Unknown model: {model_name}")

    return {
        "base_url": settings["base_url"],
        "api_key": settings["api_key"],
        "model": settings["models"][model_name],
    }
