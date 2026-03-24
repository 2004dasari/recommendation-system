from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from recommender import recommend_products
from schemas import UserCreate, ProductCreate, ActivityCreate, BulkData

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------- ROOT --------------------
@app.get("/")
def home():
    return {"message": "Recommendation System Running"}

# -------------------- USER --------------------
@app.post("/add_user")
def add_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(name=user.name.strip())
    db.add(new_user)
    db.commit()
    return {"message": "User added"}

# -------------------- PRODUCT --------------------
@app.post("/add_product")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    clean_name = product.name.strip().lower()
    clean_category = product.category.strip().lower()

    new_product = models.Product(
        name=clean_name,
        category=clean_category
    )
    db.add(new_product)
    db.commit()
    return {"message": "Product added"}

# -------------------- ACTIVITY --------------------
@app.post("/activity")
def add_activity(activity: ActivityCreate, db: Session = Depends(get_db)):
    new_activity = models.UserActivity(
        user_id=activity.user_id,
        product_id=activity.product_id,
        action=activity.action
    )
    db.add(new_activity)
    db.commit()
    return {"message": "Activity recorded"}

# -------------------- BULK INSERT (IMPORTANT) --------------------
@app.post("/bulk_add")
def bulk_add(data: BulkData, db: Session = Depends(get_db)):
    
    # Add products
    for product in data.products:
        new_product = models.Product(
            name=product.name.strip().lower(),
            category=product.category.strip().lower()
        )
        db.add(new_product)

    db.commit()

    # Add activities
    for activity in data.activities:
        new_activity = models.UserActivity(
            user_id=activity.user_id,
            product_id=activity.product_id,
            action=activity.action
        )
        db.add(new_activity)

    db.commit()

    return {"message": "Bulk data added successfully"}

# -------------------- RECOMMENDATION --------------------
@app.get("/recommend/{user_id}")
def get_recommendation(user_id: int, db: Session = Depends(get_db)):
    activities = db.query(models.UserActivity).all()
    products = db.query(models.Product).all()

    recs = recommend_products(user_id, activities, products)

    return [{"id": p.id, "name": p.name} for p in recs]