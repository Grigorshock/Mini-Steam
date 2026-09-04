from sqlalchemy import Integer, Float, String
from sqlalchemy.orm import Mapped, mapped_column
from pydantic import BaseModel, ConfigDict
from database import Base

class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(String)
    price: Mapped[float] = mapped_column(Float)
    genre: Mapped[str] = mapped_column(String)


class GameResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    description: str
    price: float
    genre: str


class GameUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    genre: str | None = None

