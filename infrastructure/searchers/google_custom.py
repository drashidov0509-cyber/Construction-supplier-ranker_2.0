from googleapiclient.discovery import build
from tenacity import retry, stop_after_attempt, wait_exponential
from typing import List
from domain.models import SupplierOffer
from .base import SupplierSearcher
from config import settings
from utils.query_builder import build_search_query


class GoogleCustomSearcher(SupplierSearcher):
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1))
    async def search(self, query: str, region: str, limit: int = 12) -> List[SupplierOffer]:
        if not settings.GOOGLE_API_KEY or not settings.GOOGLE_CSE_ID:
            return []
        
        service = build("customsearch", "v1", developerKey=settings.GOOGLE_API_KEY)
        full_query = build_search_query(query, region)
        
        res = service.cse().list(
            q=full_query,
            cx=settings.GOOGLE_CSE_ID,
            num=min(limit, 10),
            gl="uz",
            lr="lang_ru|lang_uz"
        ).execute()

        offers = []
        for item in res.get("items", []):
            offers.append(SupplierOffer(
                supplier_name=item.get("title", "Поставщик")[:120],
                price_per_unit=0.0,
                total_price=0.0,
                address=region,
                website=item.get("link", ""),
                region=region,
                source="google",
                snippet=item.get("snippet", "")[:200]
            ))
        return offers