from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
import os
from dotenv import load_dotenv

load_dotenv()
    
Postgres_User = os.getenv("DB_USER")
Postgres_Password = os.getenv("DB_PASSWORD")
Postgres_Host = os.getenv("DB_HOST")
Postgres_Port = os.getenv("DB_PORT")
Postgres_DB = os.getenv("DB_NAME")

SQLALCHEMY_DATABASE_URL = f"postgresql+psycopg2://{Postgres_User}:{Postgres_Password}@{Postgres_Host}:{Postgres_Port}/{Postgres_DB}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def create_category(db: Session, name: str, slug: str, image_url: str):
    from models import Category 
    new_category = Category(
        name=name,
        slug=slug,
        image_url=image_url
    )
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

def create_product(db: Session, name: str, description: str, price: float, old_price: float, image_url: str, stock: int, category_id: int, rating: float = 5.0):
    from models import Product 
    new_product = Product(
        name=name,
        description=description,
        price=price,
        old_price=old_price,
        image_url=image_url,
        stock=stock,
        category_id=category_id,
        rating=rating
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_all_categories(db: Session):
    from models import Category 
    return db.query(Category).all()

def get_all_products(db: Session):
    from models import Product 
    return db.query(Product).all()