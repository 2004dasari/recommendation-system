from pydantic import BaseModel
from typing import List

# -------------------- USER --------------------
class UserCreate(BaseModel):
    name: str

# -------------------- PRODUCT --------------------
class ProductCreate(BaseModel):
    name: str
    category: str

# -------------------- ACTIVITY --------------------
class ActivityCreate(BaseModel):
    user_id: int
    product_id: int
    action: str

# -------------------- BULK --------------------
class BulkData(BaseModel):
    products: List[ProductCreate]
    activities: List[ActivityCreate]