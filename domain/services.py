import asyncio
from typing import List
from domain.models import TMCItem, RankedReport
from infrastructure.repositories import SupplierRepository


class RankingService:
    def __init__(self):
        self.repo = SupplierRepository()

    async def process(self, items: List[TMCItem], region: str, sources: List[str] = None) -> List[RankedReport]:
        tasks = [self.repo.find_offers(item.name, region, sources) for item in items]
        results = await asyncio.gather(*tasks)
        
        reports = []
        for item, offers in zip(items, results):
            if offers:
                reports.append(RankedReport(
                    tmc_name=item.name,
                    parameter=item.parameter,
                    unit=item.unit,
                    volume=item.volume,
                    offers=offers
                ))
        return reports