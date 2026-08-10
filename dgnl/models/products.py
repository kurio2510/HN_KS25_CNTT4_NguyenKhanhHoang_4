from sqlalchemy import Column, ForeignKey,String,Integer,Float
from sqlalchemy.orm import Relationship

class Products:
    __tablename__ = "product"

    id = Column(Integer,primary_key=True,autoincrement=True)
    product_code = Column(String(10),nullable=False,unique=True)
    price = Column(Float,nullable=False)
    category_id = Column(Integer,ForeignKey("categories.id"),nullable=False)

    category = Relationship("Categories",back_populates="product")