from abc import ABC, abstractmethod
from typing import List
from domain.models import SupplierOffer


class SupplierSearcher(ABC):
    @abstractmethod
    async def search(self, query: str, region: str, limit: int = 12) -> List[SupplierOffer]:
        pass