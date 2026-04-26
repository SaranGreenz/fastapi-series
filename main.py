from fastapi import FastAPI
from schema import HealthCheckResponse
from config import Settings
from router import product_router
from db import Base, engine
import models

settings = Settings()

app = FastAPI(title="Product CRUD operations", description="This is a simple app do implement CRUD operations", version=settings.VERSION)

Base.metadata.create_all(bind=engine)

app.include_router(product_router)

@app.get("/healthcheck", response_model=HealthCheckResponse)
def health_check():
    return {"version": settings.VERSION, "status": "active"}
