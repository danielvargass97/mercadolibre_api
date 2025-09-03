from pydantic import BaseModel
from typing import List, Optional

class Category(BaseModel):
    id: str
    name: str

class Seller(BaseModel):
    id: str
    name: str
    rating: float
    location: str

class Shipping(BaseModel):
    shipping_method: str
    cost: float
    estimated_days: int
    free_shipping: bool

class Review(BaseModel):
    user: str
    rating: int
    comment: str

class ItemDetail(BaseModel):
    id: str
    title: str
    price: float
    category: Optional[Category]
    seller: Optional[Seller]
    shipping: Optional[Shipping]
    reviews: List[Review]
