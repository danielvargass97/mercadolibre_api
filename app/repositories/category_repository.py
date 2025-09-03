import json

PRODUCTS_FILE = "data/categories.json"

def find_by_id(item_id: str):
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)
        return next((p for p in products if p["id"] == item_id), None)
