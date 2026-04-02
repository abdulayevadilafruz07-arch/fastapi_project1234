from fastapi import FastAPI
from store.urls import router as store_router
from orders.urls import router as order_router

app = FastAPI()

app.include_router(store_router)
app.include_router(order_router)

@app.get("/")
def root():
    return {"welcome": "Online Do'kon Backend tizimiga xush kelibsiz!"}