from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from app.core.auth import get_current_user
from app.models.user import User
from app.service.analyticservice import AnalyticService

router = APIRouter(prefix="/analitics", tags=["analitics"])


@router.get("/")
async def get_all(
        service: AnalyticService = Depends(AnalyticService),
        user: User = Depends(get_current_user),
):
    chart = await service.create_image(user.id)
    return StreamingResponse(
        chart,
        media_type="image/png"
    )