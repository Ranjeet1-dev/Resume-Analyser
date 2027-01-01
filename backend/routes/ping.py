from fastapi import APIRouter, HTTPException

from models import PingGeminiResponse
from services import gemini_client

router = APIRouter()


@router.get("/ping-gemini", response_model=PingGeminiResponse)
def ping_gemini() -> PingGeminiResponse:
    """Smoke test: confirm the backend can reach the Gemini API."""
    try:
        return gemini_client.ping()
    except gemini_client.GeminiError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
