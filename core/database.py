from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import models
from config import DATA_DIR, DATABASE_PATH
from models.base import Base


class DatabaseManager:
    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.engine = create_engine(f"sqlite:///{DATABASE_PATH}", echo=False)
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            expire_on_commit=False,
            bind=self.engine,
        )

    def initialize(self) -> bool:
        Base.metadata.create_all(bind=self.engine)
        return True

    def get_session(self):
        return self.SessionLocal()
