import json

PRODUCTS_FILE = "data/products.json"

def find_by_id(item_id: str):
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)
        return next((p for p in products if p["id"] == item_id), None)

def find_all():
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def find_by_seller_id(seller_id: str, limit: int = 10, offset: int = 0):
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)
        filtered = [p for p in products if p["seller_id"] == seller_id]
        return filtered[offset:offset + limit]
    
def find_by_category_id(category_id: str, limit: int = 10, offset: int = 0):
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        products = json.load(f)
        filtered = [p for p in products if p["category_id"] == category_id]
        return filtered[offset:offset + limit]