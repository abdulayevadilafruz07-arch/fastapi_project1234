from fastapi import FastAPI
from authors.urls import router as author_router
from books.urls import router as book_router



app= FastAPI()

app.include_router(book_router)
app.include_router(author_router)



app.get("/")
async def welcome():
    return {"message":"Kutubxona loyihasiga xush kelibsiz"}





