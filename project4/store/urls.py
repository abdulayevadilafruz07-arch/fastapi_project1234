from fastapi import APIRouter

router = APIRouter(prefix="/store")

@router.get("/products")
def get_products():
    return {
        "items": [
            {"id": 1, "name": "iPhone 15", "price": 1000},
            {"id": 2, "name": "MacBook Air", "price": 1200}
        ]
    }

@router.post("/cart/add")
def add_to_cart(product_id: int, quantity: int = 1):
    return {
        "status": "added",
        "product_id": product_id,
        "quantity": quantity,
        "message": "Mahsulot savatchaga muvaffaqiyatli qo'shildi"
    }