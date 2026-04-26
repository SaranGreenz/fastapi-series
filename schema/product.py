from pydantic import BaseModel, Field, ConfigDict

class ProductResponse(BaseModel):
    product_id: str
    name: str
    description: str
    price: float
    stocks: int
    in_stock: bool

    model_config = ConfigDict(from_attributes=True)
    

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=3)
    description: str = Field(..., min_length=5)
    price: float = Field(..., gt=0)
    stocks: int | None = Field(0)

class ProductUpdate(BaseModel):
    name: str | None = Field(None, min_length=3)
    description: str | None = Field(None, min_length=5)
    price: float | None = Field(None, gt=0)
    stocks: int | None = Field(None)