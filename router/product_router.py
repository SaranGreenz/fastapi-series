from fastapi import APIRouter, status, Path, HTTPException
from typing import List
from schema import ProductResponse, ProductCreate, ProductUpdate
from repository import product_repo_deps
from uuid import uuid4

router = APIRouter(prefix="/api", tags=["products"])


@router.get("/products", response_model=List[ProductResponse])
def get_products(product_repo: product_repo_deps):
    result = [ProductResponse.model_validate(p) for p in product_repo.get_products()]
    return result


@router.get("/products/{id}", response_model=ProductResponse)
def get_product(product_repo: product_repo_deps, id: str = Path(..., description="This is the Product ID")):
    existing_product = product_repo.get_product(product_id=id)

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )

    return existing_product


@router.post(
    "/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED
)
def create_product(product_repo: product_repo_deps, body: ProductCreate):

    new_product = product_repo.create_product(product=body)
    return new_product


@router.put("/products/{id}", response_model=ProductResponse)
def update_product(
    product_repo: product_repo_deps,
    body: ProductUpdate,
    id: str = Path(..., description="This is the Product ID"),
):
    updated_product = product_repo.update_product(product=body, product_id=id)

    if updated_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )

   

    return updated_product


@router.patch("/products/{id}", response_model=ProductResponse)

def patch_product(
    product_repo: product_repo_deps,
    body: ProductUpdate,
    id: str = Path(..., description="This is the Product ID"),
):
    patched_product = product_repo.patch_product(product=body, product_id=id)

    if patched_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )


    return patched_product

@router.delete("/products/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_repo: product_repo_deps, id: str = Path(..., description="This is the Product ID") ):
    

    if not(product_repo.delete_product(product_id=id)):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id: {id} is not found",
        )
    
