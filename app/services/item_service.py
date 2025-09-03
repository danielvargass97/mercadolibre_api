from app.repositories import (
    product_repository,
    seller_repository,
    category_repository,
    shipping_repository,
    review_repository
)

def get_item_by_id(item_id: str):
    product = product_repository.find_by_id(item_id)
    if not product:
        return None

    seller = seller_repository.find_by_id(product["seller_id"])
    category = category_repository.find_by_id(product["category_id"])
    shipping = shipping_repository.find_by_id(product["shipping_id"])
    reviews = review_repository.find_by_product_id(item_id)

    return {
        "id": product["id"],
        "title": product["title"],
        "price": product["price"],
        "category": category,
        "seller": seller,
        "shipping": shipping,
        "reviews": reviews
    }

def get_all_items():
    products = product_repository.find_all()
    if not products:
        return []
    for product in products:
        seller = seller_repository.find_by_id(product["seller_id"])
        category = category_repository.find_by_id(product["category_id"])
        shipping = shipping_repository.find_by_id(product["shipping_id"])
        reviews = review_repository.find_by_product_id(product["id"])

        product["category"] = category
        product["seller"] = seller
        product["shipping"] = shipping
        product["reviews"] = reviews

    return products

def get_items_by_seller(seller_id: str, limit: int = 10, offset: int = 0):
    products = product_repository.find_by_seller_id(seller_id, limit, offset)
    if not products:
        return []
    for product in products:
        seller = seller_repository.find_by_id(product["seller_id"])
        category = category_repository.find_by_id(product["category_id"])
        shipping = shipping_repository.find_by_id(product["shipping_id"])
        reviews = review_repository.find_by_product_id(product["id"])

        product["category"] = category
        product["seller"] = seller
        product["shipping"] = shipping
        product["reviews"] = reviews

    return products

def get_items_by_category(category_id: str, limit: int = 10, offset: int = 0):
    products = product_repository.find_by_category_id(category_id, limit, offset)
    if not products:
        return []
    for product in products:
        seller = seller_repository.find_by_id(product["seller_id"])
        category = category_repository.find_by_id(product["category_id"])
        shipping = shipping_repository.find_by_id(product["shipping_id"])
        reviews = review_repository.find_by_product_id(product["id"])

        product["category"] = category
        product["seller"] = seller
        product["shipping"] = shipping
        product["reviews"] = reviews

    return products

