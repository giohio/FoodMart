from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, get_all_categories, get_all_products

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/api/categories")
def fetch_categories(db: Session = Depends(get_db)):
    categories = get_all_categories(db)
    return [{"id": c.id, "name": c.name, "slug": c.slug, "image_url": c.image_url} for c in categories]

@router.get("/api/products")
def fetch_products(db: Session = Depends(get_db)):
    products = get_all_products(db)
    return [{"id": p.id, "name": p.name, "description": p.description, "image_url": p.image_url, "price": p.price, "old_price": p.old_price, "stock": p.stock, "category_id": p.category_id, "rating": p.rating} for p in products]