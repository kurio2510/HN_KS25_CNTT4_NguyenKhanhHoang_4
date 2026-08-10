from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL ="mysql+pymysql://root:booiscareyou@locahost:3306/store_db"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(
    autoflush=False,
    bind=engine,
    autocommit=False
)
Base = declarative_base()

def get_db():
    db = session_local
    try:
        yield db
    finally:
        db.close_all()