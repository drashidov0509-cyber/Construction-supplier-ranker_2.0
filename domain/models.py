from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TMCItem:
    name: str
    parameter: str
    unit: str
    volume: float
    item_type: str = "material"  # material / service


@dataclass
class SupplierOffer:
    supplier_name: str
    price_per_unit: float
    total_price: float
    address: str
    website: str
    region: str
    delivery_days: Optional[int] = None
    rating: Optional[float] = None
    source: str = "google"
    snippet: str = ""


@dataclass
class RankedReport:
    tmc_name: str
    parameter: str
    unit: str
    volume: float
    offers: List[SupplierOffer]