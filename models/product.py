from db import Base
from sqlalchemy import Column, Integer, Float, Boolean, String, CheckConstraint
from uuid import uuid4


class Product(Base):
    __tablename__ = "products"
    product_id: str = Column(String, primary_key=True, index=True, default=lambda : str(uuid4()))
    name: str = Column(String, nullable=False)
    description: str = Column(String, nullable=False)
    price: float = Column(Float, nullable=False)
    stocks: int = Column(Integer, nullable=False)
    in_stock: bool = Column(Boolean, default=False)

    __table_args__ = (
        CheckConstraint("price > 0", name="check_price_value"),
        CheckConstraint("stocks >= 0", name="check_stock_value")
    )