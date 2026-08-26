from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import models


app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.get("/")
def read_root():
    return {"message": "AI Shopping Assistant API is running"}

class SearchRequest(BaseModel):
    query: str

@app.post("/search")
def search_products(request: SearchRequest):
    return {
        "received_query": request.query,
        "message": "Search request received successfully"
    }

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    return products

class ProductSearchFilters(BaseModel):
    category: str | None = None
    color: str | None = None
    size: str | None = None
    material: str | None = None
    max_price: float | None = None

@app.post("/products/search")
def search_products_by_filters(
    filters: ProductSearchFilters,
    db: Session = Depends(get_db),
):
    query = db.query(models.Product)

    if filters.category:
        query = query.filter(models.Product.category == filters.category)

    if filters.color:
        query = query.filter(models.Product.color == filters.color)

    if filters.size:
        query = query.filter(models.Product.size == filters.size)

    if filters.material:
        query = query.filter(models.Product.material == filters.material)

    if filters.max_price is not None:
        query = query.filter(models.Product.price <= filters.max_price)

    return query.all()