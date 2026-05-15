from typing import List
from domain.models import SupplierOffer
from .base import SupplierSearcher


class MockConstructionSearcher(SupplierSearcher):
    async def search(self, query: str, region: str, limit: int = 12) -> List[SupplierOffer]:
        return [
            SupplierOffer(
                supplier_name=f"СтройМаркет {query}",
                price_per_unit=98000,
                total_price=980000,
                address=f"{region}, Сергели",
                website="https://example.uz",
                region=region,
                source="mock",
                snippet="Лучшая цена в Ташкенте"
            ),
            SupplierOffer(
                supplier_name=f"УзСтройСнаб {query}",
                price_per_unit=125000,
                total_price=1250000,
                address=f"{region}, Чиланзар",
                website="https://test.uz",
                region=region,
                source="mock",
                snippet="С доставкой по городу"
            )
        ]