from sqlalchemy import create_engine, text
from config import DATA_DIR, DATABASE_PATH

class DatabaseManager:
    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.engine = create_engine(f"sqlite:///{DATABASE_PATH}", echo=False)

    def initialize(self):
        with self.engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS system_info (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT UNIQUE NOT NULL,
                    value TEXT NOT NULL
                )
            """))
            conn.execute(text("""
                INSERT OR IGNORE INTO system_info (key, value)
                VALUES ('initialized', 'true')
            """))
        return True
