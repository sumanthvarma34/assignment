from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.models import Product


DEFAULT_PRODUCTS = [
    {"name": "Wireless Mouse", "description": "2.4GHz wireless mouse", "price": 19.99, "sku": "MOUSE-001"},
    {"name": "Mechanical Keyboard", "description": "Blue switches mechanical keyboard", "price": 59.99, "sku": "KEYB-001"},
    {"name": "USB-C Hub", "description": "7-in-1 USB-C hub", "price": 29.99, "sku": "HUB-001"},
    {"name": "Laptop Stand", "description": "Adjustable aluminum stand", "price": 24.99, "sku": "STND-001"},
]


def seed_products(db: Session) -> None:
    existing = db.execute(select(Product.id).limit(1)).first()
    if existing:
        return

    for p in DEFAULT_PRODUCTS:
        db.add(Product(**p))
    db.commit()
