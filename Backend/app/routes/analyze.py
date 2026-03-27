from fastapi import APIRouter, Depends, Request

from app.models.sector_model import Sector
from app.security.auth import require_token
from app.services.news_service import NewsService
from app.services.ai_service import AIService
from app.utils.markdown_formatter import format_markdown

router = APIRouter()


@router.get("/analyze/{sector}")
async def analyze_sector(
    sector: Sector,
    request: Request,
    token: str = Depends(require_token)
):
    ip = request.client.host if request.client else "unknown"
    request.app.state.sessions.touch(ip)
    request.app.state.limiter.check(ip)

    news_service = NewsService()
    headlines = await news_service.fetch_news(sector.value)

    ai_service = AIService()
    report = await ai_service.analyze(sector.value, headlines)

    report = format_markdown(report)

    return {
        "sector": sector.value,
        "report": report
    }