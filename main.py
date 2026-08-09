from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Game(BaseModel):
    name: str
    description: str
    price: float
    genre: str


gamesid = {
    1: Game(name="Counter-Strike 2",
              description="Легендарный командный шутер с улучшенной графикой и физикой на движке Source 2",
              price=0,
              genre="FPS"),
    2: Game(name="Ready or Not",
              description="Тактический реалистичный шутер о спецоперациях полиции в городских условиях",
              price=1799,
              genre="Tactical Shooter"),
    3: Game(name="Dota 2",
              description="Культовая MOBA с глубокой стратегией, множеством героев и огромным киберспортивным сообществом",
              price=0,
              genre="MOBA"
              )}


@app.get("/")
def root():
    return {"message": "Hello World"}


@app.get("/games", response_model=list[Game])
def games():
    return [
        {
            "name": "Counter-Strike 2",
            "description": "Легендарный командный шутер с улучшенной графикой и физикой на движке Source 2",
            "price": 0,
            "genre": "FPS"
        },
        {
            "name": "Ready or Not",
            "description": "Тактический реалистичный шутер о спецоперациях полиции в городских условиях",
            "price": 1799,
            "genre": "Tactical Shooter"
        },
        {
            "name": "Dota 2",
            "description": "Культовая MOBA с глубокой стратегией, множеством героев и огромным киберспортивным сообществом",
            "price": 0,
            "genre": "MOBA"
        }
    ]


@app.get("/games/{game_id}")
def games_id(game_id: int):
    global gamesid
    a = gamesid.get(game_id, "Error 404")
    if a == "Error 404":
        raise HTTPException(status_code=404)
    return a