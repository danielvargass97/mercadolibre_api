import json

REVIEWS_FILE = "data/reviews.json"

def find_by_product_id(item_id: str):
    with open(REVIEWS_FILE, "r", encoding="utf-8") as f:
        reviews = json.load(f)
        # Devuelve todas las reviews de ese producto
        return [r for r in reviews if r["product_id"] == item_id]
