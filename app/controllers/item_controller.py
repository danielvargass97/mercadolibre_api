from fastapi import APIRouter, HTTPException, Query
from app.services import item_service
from app.models.item_detail import ItemDetail

router = APIRouter()

@router.get("/seller/{seller_id}")
def get_items_by_seller(seller_id: str, limit: int = Query(10, ge=1), offset: int = Query(0, ge=0)):
    items = item_service.get_items_by_seller(seller_id, limit, offset)
    if not items:
        raise HTTPException(status_code=404, detail="No items found for this seller")
    return items

@router.get("/category/{category_id}")
def get_items_by_category(category_id: str, limit: int = Query(10, ge=1), offset: int = Query(0, ge=0)):
    items = item_service.get_items_by_category(category_id, limit, offset)
    if not items:
        raise HTTPException(status_code=404, detail="No items found for this category")
    return items

@router.get("/{item_id}", response_model=ItemDetail)
def get_item_detail(item_id: str):
    item = item_service.get_item_by_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.get("/")
def get_all_items():
    items = item_service.get_all_items()
    if not items:
        raise HTTPException(status_code=404, detail="No items found")
    return items