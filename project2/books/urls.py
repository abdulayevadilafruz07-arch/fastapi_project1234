from fastapi import  APIRouter

router = APIRouter(prefix="/books")

@router.get("/list")
async def list_books():
    return {"books": ["O'tkan kunlar", "Dunyoning ishlari", "Kecha va kunduz"]}


@router.post("/new")
async def create_book(title: str, year: int):
    return {
        "book_title": title,
        "published_year": year,
        "message": "Kitob bazaga qoshildi"
    }
