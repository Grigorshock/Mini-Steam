from sqlalchemy  import create_engine
from sqlalchemy.orm  import DeclarativeBese

DATABASE_URL = ...

engine = create_engine(DATABASE_URL)

class Base(DeclarativeBese):
    pass
