from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    product_code : str = Field(min_length=4, max_length=10)
    price : float = Field(gt=0)
    category_id : int

class ProductResponse(ProductCreate):
    id : int

    class Config:
        orm_mode = True