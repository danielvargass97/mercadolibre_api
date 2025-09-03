from fastapi import FastAPI
from app.controllers import item_controller, shipping_controller, review_controller

app = FastAPI(title="MercadoLibre API")

app.include_router(item_controller.router, prefix="/api/items", tags=["Items"])
app.include_router(shipping_controller.router, prefix="/api/shipping", tags=["Shipping"])
app.include_router(review_controller.router, prefix="/api/reviews", tags=["Reviews"])