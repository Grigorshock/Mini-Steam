from database import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import HTTPException, Depends, APIRouter
from models.game_model import Game, GameResponse, GameUpdate


game_router = APIRouter(prefix="/games", tags=["games"])


@game_router.get("", response_model=list[GameResponse])
def games(db: Session = Depends(get_db)):
    result = db.scalars(select(Game))
    return result.all()


@game_router.get("/{game_id}")
def game(game_id: int, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    return result


@game_router.post("")
def create_game(game: GameResponse, db: Session = Depends(get_db)):
    try:
        db_game = Game(**game.model_dump())
        db.add(db_game)
        db.commit()
        db.refresh(db_game)
        return db_game
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")



@game_router.delete("/{game_id}")
def delete_game(game_id: int, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    db.delete(result)
    db.commit()


@game_router.put("/{game_id}")
def put_game(game_id: int, changes: GameResponse, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    for key, value in changes.model_dump().items():
        setattr(result, key, value)
    db.commit()
    db.refresh(result)
    return result


@game_router.patch("/{game_id}")
def patch_game(game_id: int, changes: GameUpdate, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    for key, value in changes.model_dump(exclude_unset=True).items():
        setattr(result, key, value)
    db.commit()
    db.refresh(result)
    return result
