from fastapi import FastAPI
from app.database import engine, Base
from app.router.product_router import product

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Management API")

# Đăng ký router
app.include_router(product.router)

@app.get("/")
def root():
    return {"message": "Welcome to Product Management API"}