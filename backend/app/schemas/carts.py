from pydantic import BaseModel, ConfigDict, Field


class CartCreateResponse(BaseModel):
    token: str


class CartItemUpsert(BaseModel):
    product_id: int
    quantity: int = Field(ge=1, le=999)


class CartItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    product_id: int
    quantity: int
    name: str
    price: float
    line_total: float


class CartOut(BaseModel):
    token: str
    items: list[CartItemOut]
    total: float
