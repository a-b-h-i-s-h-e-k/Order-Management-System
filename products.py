from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import schemas, services
from ..dependencies import get_db, require_admin
from ..cache import TTLCache
from ..config import settings

router = APIRouter(prefix="/products", tags=["Products"])

product_cache = TTLCache()


@router.post("/", response_model=schemas.ProductResponse)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    created = services.create_product(db, product.name, product.price, product.stock)
    product_cache.clear()
    return created


@router.get("/", response_model=list[schemas.ProductResponse])
def get_products(db: Session = Depends(get_db)):
    cached = product_cache.get("all_products")
    if cached is not None:
        return cached

    products = services.get_all_products(db)
    product_cache.set("all_products", products, settings.product_cache_ttl_seconds)
    return products