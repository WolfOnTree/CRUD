from fastapi import Depends

from app.repos.analytic_repo import AnalyticRepo
from app.service.chart import create_chart


class AnalyticService:
    def __init__(self, repo = Depends(AnalyticRepo)):
        self.repo = repo

    async def create_image(self, user_id: int):
        statistics = await self.repo.get_status_and_cout(user_id)
        png = create_chart(statistics)
        return png








