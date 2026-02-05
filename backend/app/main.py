from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import engine, SessionLocal
from app.db.base import Base
from app.db.seed import seed_products
from app.api.routes.products import router as products_router
from app.api.routes.carts import router as carts_router
from app.api.routes.orders import router as orders_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Simple E-Commerce API",
        version="1.0.0",
        description="Products, Cart, Orders, and Order Status tracking",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_list(),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.on_event("startup")
    def on_startup():
        Base.metadata.create_all(bind=engine)
        db: Session = SessionLocal()
        try:
            seed_products(db)
        finally:
            db.close()

    app.include_router(products_router)
    app.include_router(carts_router)
    app.include_router(orders_router)

    @app.get("/health", tags=["system"])
    def health():
        return {"status": "ok"}

    return app


app = create_app()
