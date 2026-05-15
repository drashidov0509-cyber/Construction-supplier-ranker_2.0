from typing import List
from infrastructure.searchers.google_custom import GoogleCustomSearcher
from infrastructure.searchers.mock import MockConstructionSearcher
from domain.models import SupplierOffer


class SupplierRepository:
    def __init__(self):
        self.searchers = {
            "google": GoogleCustomSearcher(),
            "mock": MockConstructionSearcher(),
        }

    async def find_offers(self, tmc: str, region: str, sources: List[str] = None) -> List[SupplierOffer]:
        if not sources:
            sources = ["google", "mock"]
        
        all_offers = []
        for src in sources:
            if src in self.searchers:
                offers = await self.searchers[src].search(tmc, region)
                all_offers.extend(offers)
        
        return sorted(all_offers, key=lambda x: x.price_per_unit if x.price_per_unit > 0 else 999999)