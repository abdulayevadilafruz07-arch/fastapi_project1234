from fastapi import APIRouter

router = APIRouter(prefix="/products")

@router.get("/all")
def get_products():
    return {"products": ["Laptop", "Phone", "Mouse"]}

@router.post("/add")
def add_product(item_name: str, price: int):
    return {"status": "success", "item": item_name, "price": price}




