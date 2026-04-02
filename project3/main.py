from fastapi import FastAPI
from courses.urls import router as course_router
from students.urls import router as student_router


app = FastAPI()


app.include_router(course_router)
app.include_router(student_router)

@app.get("/")
def status():
    return {"platform_status": "Online", "version": "1.0.0"}