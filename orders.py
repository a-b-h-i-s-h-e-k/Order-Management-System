from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import schemas, services
from ..dependencies import get_db, get_current_user, require_admin

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=schemas.OrderResponse)
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    items_data = [item.model_dump() for item in order.items]
    return services.create_order(
        db=db,
        user_id=current_user.id,
        items_data=items_data,
        user_email=current_user.email,
    )


@router.get("/me", response_model=list[schemas.OrderResponse])
def get_my_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return services.get_my_orders(db, current_user.id)


@router.get("/", response_model=list[schemas.OrderResponse])
def get_all_orders(
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    return services.get_all_orders(db)


@router.patch("/{order_id}/status", response_model=schemas.OrderResponse)
def update_status(
    order_id: int,
    payload: schemas.OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    return services.update_order_status(db, order_id, payload.status)