import json
from typing import List
from app.models.item_detail import Review

REVIEWS_FILE = "data/reviews.json"

def find_by_product_id(item_id: str) -> List[Review]:
    with open(REVIEWS_FILE, "r", encoding="utf-8") as f:
        reviews = json.load(f)
        product_reviews = [Review(**r) for r in reviews if r["product_id"] == item_id]
        return product_reviews
