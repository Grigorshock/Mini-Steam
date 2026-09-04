from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from fastapi import Depends, APIRouter, HTTPException
from models.user_model import User, UserResponse, UserUpdate

user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.get("")
def get_users(db: Session = Depends(get_db)):
    result = db.scalars(select(User))
    return result.all()


@user_router.get("/{user_id}")
def get_users(user_id, db: Session = Depends(get_db)):
    result = db.scalars(select(User).where(User.id == user_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return result


@user_router.post("")
def create_user(user: UserResponse, db: Session = Depends(get_db)):
    try:
        db_user = User(**user.model_dump())
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")


@user_router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.scalars(select(User).where(User.id == user_id)).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()


@user_router.put("/{user_id}")
def put_user(user_id: int, changes: UserResponse, db: Session = Depends(get_db)):
    db_user = db.scalars(select(User).where(User.id == user_id)).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    for key, value in changes.model_dump().items():
        setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    return db_user


@user_router.patch("/{user_id}")
def patch_user(user_id: int, changes: UserUpdate, db: Session = Depends(get_db)):
    result = db.scalars(select(User).where(User.id == user_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    for key, value in changes.model_dump(exclude_unset=True).items():
        setattr(result, key, value)
    db.commit()
    db.refresh(result)
    return result
