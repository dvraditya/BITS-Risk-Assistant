from pydantic import BaseModel
from typing import Literal

class ShopDetails(BaseModel):
    store_name: str
    Address: str
    merchant_category: str
    store_mobility: Literal["fixed", "movable"]
    store_type: str
    revenue_band: Literal["low", "medium", "large"]

class ReviewResult(BaseModel):
    review_required: bool
    reason: str
    extracted_details: ShopDetails
