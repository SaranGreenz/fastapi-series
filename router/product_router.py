from fastapi import APIRouter, status, Path, HTTPException
from typing import List
from schema import ProductResponse, ProductCreate, ProductUpdate
from db import db_deps
from uuid import uuid4

router = APIRouter(prefix="/api", tags=["products"])


@router.get("/products", response_model=List[ProductResponse])
def get_products(db: db_deps):
    return db.products


@router.get("/products/{id}", response_model=ProductResponse)
def get_product(db: db_deps, id: str = Path(..., description="This is the Product ID")):
    existing_product = next((p for p in db.products if p.product_id == id), None)

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )

    return existing_product


@router.post(
    "/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED
)
def create_product(db: db_deps, body: ProductCreate):
    new_product = ProductResponse(
        product_id=str(uuid4()),
        name=body.name,
        description=body.description,
        stocks=body.stocks,
        price=body.price,
        in_stock=body.stocks > 0,
    )
    db.products.append(new_product)
    return new_product


@router.put("/products/{id}", response_model=ProductResponse)
def update_product(
    db: db_deps,
    body: ProductUpdate,
    id: str = Path(..., description="This is the Product ID"),
):
    existing_product = next((p for p in db.products if p.product_id == id), None)

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )

    existing_product.name = body.name
    existing_product.description = body.description
    existing_product.stocks = body.stocks
    existing_product.price = body.price
    existing_product.price = body.price > 0

    return existing_product


@router.patch("/products/{id}", response_model=ProductResponse)
def patch_product(
    db: db_deps,
    body: ProductUpdate,
    id: str = Path(..., description="This is the Product ID"),
):
    existing_product = next((p for p in db.products if p.product_id == id), None)

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )

    update_data = body.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_product, key, value)

    if "stocks" in update_data:
        existing_product.in_stock = update_data["stocks"] > 0

    return existing_product

@router.delete("/products/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(db: db_deps, id: str = Path(..., description="This is the Product ID") ):
    product_index = next((i for i, p in enumerate(db.products) if p.product_id == id), None)

    if product_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )
    
    db.products.pop(product_index)