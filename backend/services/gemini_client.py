import logging
import os

from google import genai
from google.genai import errors, types

from models import PingGeminiResponse

logger = logging.getLogger(__name__)

# The SDK calls the stable v1 API, which does not serve the "-latest" aliases.
DEFAULT_MODEL = "gemini-3.5-flash-lite"
REQUEST_TIMEOUT_MS = 30_000
PING_PROMPT = "Reply with one short, friendly sentence confirming you are online."


class GeminiError(Exception):
    """A Gemini call failed; the message is safe to show to the user."""


def ping() -> PingGeminiResponse:
    model = os.getenv("GEMINI_MODEL") or DEFAULT_MODEL
    return PingGeminiResponse(model=model, message=_generate(model, PING_PROMPT))


def _generate(model: str, prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_key_here":
        raise GeminiError("GEMINI_API_KEY is not set. Add it to backend/.env and restart.")

    try:
        with genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                timeout=REQUEST_TIMEOUT_MS,
                retry_options=types.HttpRetryOptions(attempts=2),
            ),
        ) as client:
            text = client.models.generate_content(model=model, contents=prompt).text
    except errors.APIError as exc:
        logger.exception("Gemini API returned an error")
        raise GeminiError(f"Gemini API error ({exc.code}): {exc.message}") from exc
    except Exception as exc:
        logger.exception("Gemini request failed")
        raise GeminiError("Could not reach the Gemini API.") from exc

    if not text:
        raise GeminiError("Gemini returned an empty response.")
    return text.strip()
