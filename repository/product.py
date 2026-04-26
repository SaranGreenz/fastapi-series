from sqlalchemy.orm import Session
from models import Product
from typing import List, Annotated
from schema import ProductCreate, ProductUpdate
from db import db_deps
from fastapi import Depends

class ProductRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_products(self) -> List[Product]:
        return self.db.query(Product).all()

    def get_product(self, product_id: str) -> Product:
        return self.db.query(Product).filter(Product.product_id == product_id).first()

    def create_product(self, product: ProductCreate) -> Product:
        new_product = Product(
            name=product.name,
            description=product.description,
            stocks=product.stocks,
            price=product.price,
            in_stock=product.stocks > 0
        )

        self.db.add(new_product)
        self.db.commit()
        self.db.refresh(new_product)

        return new_product

    def update_product(self, product: ProductUpdate, product_id: str) -> Product:
        existing_product = self.get_product(product_id=product_id)

        if existing_product is None:
            return None

        existing_product.name = product.name
        existing_product.description = product.description
        existing_product.price = product.price
        existing_product.stocks = product.stocks
        existing_product.in_stock = product.stocks > 0

        self.db.commit()
        self.db.refresh(existing_product)

        return existing_product

    def patch_product(self, product: ProductUpdate, product_id: str) -> Product:
        existing_product = self.get_product(product_id=product_id)

        if existing_product is None:
            return None

        update_data = product.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(existing_product, key, value)
        if "stocks" in update_data:
            existing_product.in_stock = update_data["stocks"] > 0
        self.db.commit()
        self.db.refresh(existing_product)
        return existing_product

    def delete_product(self, product_id: str) -> bool:
        existing_product = self.get_product(product_id=product_id)

        if existing_product is None:
            return False
        
        self.db.delete(existing_product)
        self.db.commit()
        return True

def get_product_repo(db: db_deps) -> ProductRepository:
    return ProductRepository(db)


product_repo_deps = Annotated[ProductRepository, Depends(get_product_repo)]