from pydantic import BaseModel, ConfigDict
from datetime import datetime


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    price: float
    sku: str
    created_at: datetime
