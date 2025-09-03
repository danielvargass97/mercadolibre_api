from fastapi import APIRouter, HTTPException
from typing import List
from app.services import review_service
from app.models.item_detail import Review

router = APIRouter()

@router.get("/{item_id}", response_model=List[Review])
def get_reviews(item_id: str):
    reviews = review_service.find_by_product_id(item_id)
    if not reviews:
        raise HTTPException(status_code=404, detail="No reviews found for this item")
    return reviews
