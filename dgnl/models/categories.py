from sqlalchemy import Column,String,Integer
from sqlalchemy.orm import Relationship

class Categories:
    __tablename__ = "categorie"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50),nullable=False,unique=True)

    product = Relationship("Products",back_populates="category")