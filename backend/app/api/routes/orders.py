from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.api.deps import get_db
from app.db.models import Cart, Order, OrderItem, OrderStatus
from app.schemas.orders import (
    PlaceOrderRequest,
    OrderOut,
    OrderStatusOut,
    UpdateOrderStatusRequest,
)

router = APIRouter(prefix="/orders", tags=["orders"])


def _order_to_out(order: Order) -> OrderOut:
    total = 0.0
    items_out = []
    for oi in order.items:
        line_total = oi.price * oi.quantity
        total += line_total
        items_out.append(
            {
                "product_id": oi.product_id,
                "name": oi.name,
                "price": oi.price,
                "quantity": oi.quantity,
                "line_total": round(line_total, 2),
            }
        )
    return OrderOut(
        id=order.id,
        cart_token=order.cart_token,
        status=order.status,
        created_at=order.created_at,
        items=items_out,
        total=round(total, 2),
    )


@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def place_order(payload: PlaceOrderRequest, db: Session = Depends(get_db)):
    cart = db.execute(select(Cart).where(Cart.token == payload.cart_token)).scalar_one_or_none()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    if not cart.items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    order = Order(cart_token=cart.token, status=OrderStatus.PENDING)
    db.add(order)
    db.flush()  # get order.id

    for ci in cart.items:
        db.add(
            OrderItem(
                order_id=order.id,
                product_id=ci.product_id,
                name=ci.product.name,
                price=ci.product.price,
                quantity=ci.quantity,
            )
        )

    # Clear cart after placing order
    for ci in list(cart.items):
        db.delete(ci)

    db.commit()
    db.refresh(order)
    order.items  # load
    return _order_to_out(order)


@router.get("", response_model=list[OrderOut])
def list_orders(db: Session = Depends(get_db)):
    orders = db.execute(select(Order).order_by(Order.id.desc())).scalars().all()
    # load items
    for o in orders:
        o.items
    return [_order_to_out(o) for o in orders]


@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.execute(select(Order).where(Order.id == order_id)).scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.items
    return _order_to_out(order)


@router.get("/{order_id}/status", response_model=OrderStatusOut)
def get_order_status(order_id: int, db: Session = Depends(get_db)):
    order = db.execute(select(Order).where(Order.id == order_id)).scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return OrderStatusOut(order_id=order.id, status=order.status)


# Demo/admin endpoint to change status (for testing status tracking UI)
@router.patch("/{order_id}/status", response_model=OrderStatusOut)
def update_order_status(order_id: int, payload: UpdateOrderStatusRequest, db: Session = Depends(get_db)):
    order = db.execute(select(Order).where(Order.id == order_id)).scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = payload.status
    db.commit()
    return OrderStatusOut(order_id=order.id, status=order.status)
