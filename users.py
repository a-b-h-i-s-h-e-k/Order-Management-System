from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import schemas, services
from ..dependencies import get_current_user, require_admin, get_db

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=schemas.UserResponse)
def read_me(current_user=Depends(get_current_user)):
    return current_user


@router.get("/", response_model=list[schemas.UserResponse])
def read_users(
    db: Session = Depends(get_db),
    current_user=Depends(require_admin),
):
    return services.get_all_users(db)