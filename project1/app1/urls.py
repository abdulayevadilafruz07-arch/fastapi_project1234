from fastapi import APIRouter

router = APIRouter(prefix="/users")



@router.get("/")
def get_users():
    return {"message": "Barcha foydalanuvchilar ro'yxati"}


@router.post("/create")
def create_user(name: str):
    return {"message": f"Foydalanuvchi {name} yaratildi"}