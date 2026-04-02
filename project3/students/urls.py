from fastapi import APIRouter
import asyncio

router = APIRouter(prefix="/students")

@router.get("/")
async def all_students():
    return {"students": ["Vali", "Ali", "Olim"]}

# Asinxron funksiya (async def)
@router.post("/enroll")
async def enroll_student(name: str, course_id: int):
    # Bu yerda 2 soniya "kutish" jarayonini simulyatsiya qilamiz
    await asyncio.sleep(2)
    return {
        "message": f"{name} muvaffaqiyatli kursga yozildi",
        "course_id": course_id
    }