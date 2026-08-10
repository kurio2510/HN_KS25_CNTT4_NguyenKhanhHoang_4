from fastapi import HTTPException,status,FastAPI
import models
from schemas.Product import ProductCreate,ProductResponse
from database import Base
app = FastAPI()

@app.get("/products")
def get_product():
    pass

@app.post("/products")
def add_product(product: ProductCreate):
    pass

@app.delete("/products/{id}")
def delete_product(id: int):
    pass
