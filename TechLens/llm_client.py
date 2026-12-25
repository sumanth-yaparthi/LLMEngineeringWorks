
from openai import (
    OpenAI,
    APIStatusError,
    APITimeoutError,
    APIConnectionError,
)

from TechLens.config import get_provider_settings
from TechLens.prompts import SYSTEM_PROMPT, build_user_prompt


def generate_explanation(
    provider: str,
    model_name: str,
    question: str,
    learning_level: str = "Intermediate",
):
    """
    Generate a technical explanation using the selected AI provider.

    Returns text progressively as the model generates it.
    """

    settings = get_provider_settings(provider, model_name)

    # Validate API key
    if provider != "Ollama" and not settings["api_key"]:
        raise ValueError(
            f"API key is missing for {provider}. "
            "Please check your .env file."
        )

    # Create OpenAI-compatible client
    client = OpenAI(
        base_url=settings["base_url"],
        api_key=settings["api_key"] or "ollama",
        timeout=180.0 if provider == "Ollama" else 60.0,
        max_retries=0,
    )

    try:
        # Request a streaming response
        response = client.chat.completions.create(
            model=settings["model"],
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": build_user_prompt(
                        question,
                        learning_level,
                    ),
                },
            ],
            temperature=0.4,
            stream=True,
        )

        # Yield generated text as it arrives
        for chunk in response:

            if not chunk.choices:
                continue

            content = chunk.choices[0].delta.content

            if content:
                yield content

    except APIStatusError as error:
        raise RuntimeError(
            f"{provider} returned HTTP {error.status_code}: "
            f"{error.message}"
        ) from error

    except APITimeoutError as error:
        raise RuntimeError(
            f"{provider} request timed out. "
            "Please try again or use another model."
        ) from error

    except APIConnectionError as error:
        if provider == "Ollama":
            raise RuntimeError(
                "Cannot connect to Ollama. "
                "Make sure Ollama is running on your machine."
            ) from error

        raise RuntimeError(
            f"Could not connect to {provider}. "
            "Check your internet connection."
        ) from error
