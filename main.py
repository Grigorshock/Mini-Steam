from fastapi import FastAPI, HTTPException
from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from models.game import Game, GameResponse, GameUpdate


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}


@app.get("/games", response_model=list[GameResponse])
def games(db: Session = Depends(get_db)):
    result = db.scalars(select(Game))
    return result.all()


@app.get("/games/{game_id}")
def game(game_id: int, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    return result


@app.post("/games")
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



@app.delete("/games/{game_id}")
def delete_game(game_id: int, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    db.delete(result)
    db.commit()


@app.put("/games/{game_id}")
def put_game(game_id: int, changes: GameResponse, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    for key, value in changes.model_dump().items():
        setattr(result, key, value)
    db.commit()
    db.refresh(result)
    return result


@app.patch("/games/{game_id}")
def patch_game(game_id: int, changes: GameUpdate, db: Session = Depends(get_db)):
    result = db.scalars(select(Game).where(Game.id == game_id)).first()
    if not result:
        raise HTTPException(status_code=404, detail="Game not found")
    for key, value in changes.model_dump(exclude_unset=True).items():
        setattr(result, key, value)
    db.commit()
    db.refresh(result)
    return result
