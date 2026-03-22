from fastapi import APIRouter, Query, HTTPException
from typing import List, Optional

router = APIRouter()

sample_products = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99},
]

# Задание 3.2
@router.get("/products/search")
async def search_products(
    keyword: str = Query(..., min_length=1),
    category: Optional[str] = None,
    limit: int = Query(10, ge=1, le=50)
):
    results = [
        p for p in sample_products
        if keyword.lower() in p["name"].lower()
        and (category is None or p["category"].lower() == category.lower())
    ]
    return results[:limit]

# Задание 3.2
@router.get("/product/{product_id}")
async def get_product(product_id: int):
    for product in sample_products:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")