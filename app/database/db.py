from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine

from contextlib import contextmanager

#load supabase key
from dotenv import load_dotenv
import os
load_dotenv()
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if SUPABASE_KEY is None:
    raise ValueError("Unable to find Supabase Key. Please check again.")

engine = create_engine(SUPABASE_KEY)
LocalSession = sessionmaker(bind=engine)

#used to create the ORM Models
class Base(DeclarativeBase):
    pass

#used to create session
@contextmanager
def get_db():
    with LocalSession() as session:
        yield session