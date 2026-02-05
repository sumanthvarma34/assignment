import secrets
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.api.deps import get_db
from app.db.models import Cart, CartItem, Product
from app.schemas.carts import CartCreateResponse, CartItemUpsert, CartOut, CartItemOut

router = APIRouter(prefix="/carts", tags=["carts"])


def _cart_to_out(db: Session, cart: Cart) -> CartOut:
    items_out: list[CartItemOut] = []
    total = 0.0
    for ci in cart.items:
        line_total = ci.quantity * ci.product.price
        total += line_total
        items_out.append(
            CartItemOut(
                id=ci.id,
                product_id=ci.product_id,
                quantity=ci.quantity,
                name=ci.product.name,
                price=ci.product.price,
                line_total=line_total,
            )
        )
    return CartOut(token=cart.token, items=items_out, total=round(total, 2))


@router.post("", response_model=CartCreateResponse, status_code=status.HTTP_201_CREATED)
def create_cart(db: Session = Depends(get_db)):
    token = secrets.token_hex(16)
    cart = Cart(token=token)
    db.add(cart)
    db.commit()
    db.refresh(cart)
    return CartCreateResponse(token=cart.token)


@router.get("/{token}", response_model=CartOut)
def get_cart(token: str, db: Session = Depends(get_db)):
    cart = db.execute(select(Cart).where(Cart.token == token)).scalar_one_or_none()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    # Ensure relationships loaded
    cart.items  # noqa: B018
    return _cart_to_out(db, cart)


@router.post("/{token}/items", response_model=CartOut)
def add_or_update_item(token: str, payload: CartItemUpsert, db: Session = Depends(get_db)):
    cart = db.execute(select(Cart).where(Cart.token == token)).scalar_one_or_none()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    product = db.execute(select(Product).where(Product.id == payload.product_id)).scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    existing = db.execute(
        select(CartItem).where(CartItem.cart_id == cart.id, CartItem.product_id == payload.product_id)
    ).scalar_one_or_none()

    if existing:
        existing.quantity = payload.quantity
    else:
        db.add(CartItem(cart_id=cart.id, product_id=payload.product_id, quantity=payload.quantity))

    db.commit()
    db.refresh(cart)
    cart.items  # load items
    return _cart_to_out(db, cart)


@router.delete("/{token}/items/{item_id}", response_model=CartOut)
def remove_item(token: str, item_id: int, db: Session = Depends(get_db)):
    cart = db.execute(select(Cart).where(Cart.token == token)).scalar_one_or_none()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    item = db.execute(
        select(CartItem).where(CartItem.id == item_id, CartItem.cart_id == cart.id)
    ).scalar_one_or_none()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found in cart")

    db.delete(item)
    db.commit()
    db.refresh(cart)
    cart.items
    return _cart_to_out(db, cart)
