from fastapi import APIRouter, HTTPException
from app.services import shipping_service
from app.models.item_detail import Shipping

router = APIRouter()

@router.get("/{shipping_id}", response_model=Shipping)
def get_shipping(shipping_id: str):
    shipping = shipping_service.find_by_id(shipping_id)
    if not shipping:
        raise HTTPException(status_code=404, detail="Shipping not found")
    return shipping
