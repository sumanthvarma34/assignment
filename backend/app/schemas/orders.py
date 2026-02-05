from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from app.db.models import OrderStatus


class PlaceOrderRequest(BaseModel):
    cart_token: str


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    name: str
    price: float
    quantity: int
    line_total: float


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    cart_token: str
    status: OrderStatus
    created_at: datetime
    items: list[OrderItemOut]
    total: float


class OrderStatusOut(BaseModel):
    order_id: int
    status: OrderStatus


class UpdateOrderStatusRequest(BaseModel):
    status: OrderStatus = Field(...)
