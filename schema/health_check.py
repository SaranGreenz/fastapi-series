from pydantic import BaseModel
from typing import Literal

class HealthCheckResponse(BaseModel):
    version: str
    status: Literal["active", "inactive"]