from fastapi import FastAPI
from app.routers import auth, users, products, categories, brands, orders, payments
from fastapi.staticfiles import StaticFiles # <-- 1. Nueva importación
import os # <-- 2. Importar os

# from fastapi.middleware.cors import CORSMiddleware

os.makedirs("static/images", exist_ok=True)

app = FastAPI(title="NexusCommerce API")

# origins = [
#     "http://localhost:3000",
#     "http://127.0.0.1:3000",
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"], # Permite GET, POST, PUT, DELETE, PATCH
#     allow_headers=["*"], # Permite enviar Tokens de autorización
# )

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(categories.router) 
app.include_router(brands.router)
app.include_router(orders.router)
app.include_router(payments.router)

@app.get("/")
def check_health():
    return {"message": "NexusCommerce API is up and running!"}