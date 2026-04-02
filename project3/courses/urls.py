from fastapi import APIRouter

router = APIRouter(prefix="/courses")

@router.get("/list")
def get_courses():
    return {"active_courses": ["Python Backend", "FastAPI Mastery", "React.js Essentials"]}

@router.post("/create")
def create_course(title: str, mentor: str):
    return {"status": "created", "course": title, "teacher": mentor}