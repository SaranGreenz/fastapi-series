from schema import ProductResponse
from typing import List, Annotated
from fastapi import Depends


class DataBase:
    products: List[ProductResponse] = []

def get_db() -> DataBase:
    return DataBase()

db_deps = Annotated[DataBase, Depends(get_db)]