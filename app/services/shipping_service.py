import json
from app.models.item_detail import Shipping

SHIPPING_FILE = "data/shipping.json"

def find_by_id(shipping_id: str):
    with open(SHIPPING_FILE, "r", encoding="utf-8") as f:
        shippings = json.load(f)
        shipping_data = next((s for s in shippings if s["id"] == shipping_id), None)
        if shipping_data:
            return Shipping(**shipping_data)
    return None
