
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(title="E-commerce API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary product storage
products = []

# Product data validation
class Product(BaseModel):
    id: int
    name: str
    price: float
    description: str


# Home API
@app.get("/")
def home():
    return {"message": "Welcome to E-commerce API"}


# Add a product
@app.post("/products")
def add_product(product: Product):

    products.append(product)

    return {
        "message": "Product added successfully",
        "product": product
    }


# Get all products
@app.get("/products")
def get_products():

    return {
        "total_products": len(products),
        "products": products
    }


# Get a single product
@app.get("/products/{product_id}")
def get_product(product_id: int):

    for product in products:
        if product.id == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


# Delete a product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for product in products:
        if product.id == product_id:
            products.remove(product)
            return {"message": "Product deleted"}

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
