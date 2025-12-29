from sqlalchemy.orm import Session
from sqlalchemy import text
from database import SessionLocal, engine, Base
from models import Category, Product
from database import create_category, create_product

def seed_database():
    # Drop all tables and recreate with new schema
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        print("Creating categories...")
        
        categories = [
            create_category(db, "Fruits & Vegetables", "fruits-vegetables", "Resources/icon-vegetables-broccoli.png"),
            create_category(db, "Breads & Sweets", "breads-sweets", "Resources/icon-bread-baguette.png"),
            create_category(db, "Beverages", "beverages", "Resources/icon-wine-glass-bottle.png"),
            create_category(db, "Soft Drinks", "soft-drinks", "Resources/icon-soft-drinks-bottle.png"),
            create_category(db, "Meat & Poultry", "meat-poultry", "Resources/icon-animal-products-drumsticks.png"),
            create_category(db, "Bakery & Flour", "bakery-flour", "Resources/icon-bread-herb-flour.png"),
            create_category(db, "Dairy Products", "dairy-products", "Resources/icon-vegetables-broccoli.png"),
            create_category(db, "Condiments & Sauces", "condiments-sauces", "Resources/icon-bread-baguette.png"),
        ]
        
        print(f"Created {len(categories)} categories")
        print("\nCreating products...")
        
        # Products for Fruits & Vegetables
        create_product(db, "Fresh Bananas", "Premium quality fresh bananas, rich in potassium", 2.99, 3.99, "Resources/thumb-bananas.png", 150, categories[0].id, 4.8)
        create_product(db, "Organic Tomatoes", "Fresh organic tomatoes, perfect for salads", 3.49, 4.49, "Resources/thumb-tomatoes.png", 120, categories[0].id, 4.9)
        create_product(db, "Crisp Cucumber", "Fresh and crunchy cucumbers", 1.99, 2.49, "Resources/thumb-cucumber.png", 100, categories[0].id, 4.7)
        
        # Products for Breads & Sweets
        create_product(db, "French Baguette", "Freshly baked French baguette", 2.49, 2.99, "Resources/product-thumb-1.png", 80, categories[1].id, 5.0)
        create_product(db, "Chocolate Muffins", "Delicious chocolate muffins", 4.99, 5.99, "Resources/product-thumb-2.png", 60, categories[1].id, 4.9)
        
        # Products for Beverages
        create_product(db, "Red Wine", "Premium red wine selection", 15.99, 19.99, "Resources/thumb-bananas.png", 50, categories[2].id, 4.6)
        create_product(db, "White Wine", "Elegant white wine", 14.99, 17.99, "Resources/thumb-cucumber.png", 45, categories[2].id, 4.7)
        
        # Products for Soft Drinks
        create_product(db, "Cola Bottle", "Refreshing cola drink", 1.99, 2.49, "Resources/thumb-tomatoes.png", 200, categories[3].id, 4.5)
        create_product(db, "Lemon Soda", "Zesty lemon flavored soda", 1.79, 2.29, "Resources/thumb-milk.png", 180, categories[3].id, 4.6)
        create_product(db, "Orange Juice", "100% fresh orange juice", 3.99, 4.99, "Resources/thumb-tomatoketchup.png", 100, categories[3].id, 4.8)
        
        # Products for Meat & Poultry
        create_product(db, "Chicken Drumsticks", "Fresh chicken drumsticks", 6.99, 8.99, "Resources/product-thumb-1.png", 75, categories[4].id, 4.7)
        create_product(db, "Chicken Breast", "Premium chicken breast", 8.99, 10.99, "Resources/product-thumb-2.png", 60, categories[4].id, 4.8)
        
        # Products for Bakery & Flour
        create_product(db, "All-Purpose Flour", "High quality baking flour", 3.99, 4.99, "Resources/thumb-bananas.png", 150, categories[5].id, 4.9)
        create_product(db, "Whole Wheat Flour", "Nutritious whole wheat flour", 4.49, 5.49, "Resources/thumb-cucumber.png", 120, categories[5].id, 4.8)
        
        # Products for Dairy Products
        create_product(db, "Fresh Milk", "Farm fresh whole milk", 3.49, 3.99, "Resources/thumb-milk.png", 100, categories[6].id, 5.0)
        create_product(db, "Low-Fat Milk", "Healthy low-fat milk", 3.29, 3.79, "Resources/thumb-milk.png", 90, categories[6].id, 4.9)
        create_product(db, "Organic Milk", "100% organic milk", 4.99, 5.99, "Resources/thumb-milk.png", 70, categories[6].id, 4.8)
        
        # Products for Condiments & Sauces
        create_product(db, "Heinz Tomato Ketchup", "Classic tomato ketchup", 2.99, 3.49, "Resources/thumb-tomatoketchup.png", 150, categories[7].id, 4.9)
        create_product(db, "Premium Ketchup", "Premium quality ketchup", 3.49, 3.99, "Resources/thumb-tomatoketchup.png", 120, categories[7].id, 4.7)
        
        print(f"\n✅ Database seeded successfully!")
        print(f"📁 Total categories: {db.query(Category).count()}")
        print(f"📦 Total products: {db.query(Product).count()}")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
