import asyncio

from fastapi import APIRouter


router = APIRouter(prefix="/orders")

@router.get("/status/{order_id}")
async def check_order_status(order_id: int):
    # Bu yerda order_id ga qarab har xil holat qaytarish mumkin
    return {"order_id": order_id, "status": "Yetkazib berilmoqda"}

@router.post("/checkout")
async def process_checkout(customer_name: str, total_price: float):
    # To'lovni qayta ishlashni simulyatsiya qilamiz (asinxron kutish)
    await asyncio.sleep(3)
    return {
        "customer": customer_name,
        "total": total_price,
        "payment": "Success",
        "message": "Buyurtmangiz qabul qilindi!"
    }