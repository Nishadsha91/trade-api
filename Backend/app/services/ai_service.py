from app.services.gemini_service import GeminiService


class AIService(GeminiService):
    """Backward-compatible alias while using OpenAI under the hood."""

