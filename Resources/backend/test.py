# test.py
from database import SessionLocal, get_all_products
db = SessionLocal()
products = get_all_products(db)
for prod in products:
    print(f"{prod.id}, {prod.name}, {prod.description}, {prod.price}, {prod.old_price}, {prod.image_url}, {prod.stock}, {prod.category_id}")
db.close()