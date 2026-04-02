from fastapi import APIRouter
router = APIRouter(prefix="/authors")


@router.get("/")
async def get_authors():
    return {"authors":["O'tkir Hoshimov", "Abdulla Qodiriy", "Cho'lpon"]}


@router.post("/add")
async def add_author(name: str, country: str):
    return {
        "status": "success",
        "author_name": name,
        "country": country
    }



