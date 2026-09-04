from fastapi import FastAPI
from routers.games import game_router
from routers.user import user_router


app = FastAPI()

app.include_router(game_router, user_router)
