from fastapi import FastAPI, HTTPException
from schemas import UserCreate, UserResponse, ProductCreate, ProductResponse
from database import users_collection, products_collection
app = FastAPI(title="User & Product API (No DB Version)")

# In-memory storage
users_db = {}
products_db = {}

# ======================
# USER ENDPOINTS
# ======================

@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    if user.email in users_db:
        raise HTTPException(status_code=400, detail="Email already exists")

    users_db[user.email] = user.dict()
    return user


@app.get("/users/{email}", response_model=UserResponse)
def get_user(email: str):
    if email not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    return users_db[email]


# ======================
# PRODUCT ENDPOINTS
# ======================

@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate):
    if product.sku in products_db:
        raise HTTPException(status_code=400, detail="SKU already exists")

    products_db[product.sku] = product.dict()
    return product


@app.get("/products/{sku}", response_model=ProductResponse)
def get_product(sku: str):
    if sku not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")

    return products_db[sku]