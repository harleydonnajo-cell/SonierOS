from sqlalchemy import create_engine, text
from config import DATA_DIR, DATABASE_PATH


class DatabaseManager:
    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.engine = create_engine(f"sqlite:///{DATABASE_PATH}", echo=False)

    def initialize(self) -> bool:
        with self.engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS system_info (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT UNIQUE NOT NULL,
                    value TEXT NOT NULL
                )
            """))

            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS app_settings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT UNIQUE NOT NULL,
                    value TEXT NOT NULL
                )
            """))

            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS audit_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    action TEXT NOT NULL,
                    details TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """))

            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS entities (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    entity_type TEXT NOT NULL,
                    status TEXT DEFAULT 'active',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """))

            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS accounts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    entity_id INTEGER,
                    name TEXT NOT NULL,
                    account_type TEXT NOT NULL,
                    balance NUMERIC DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(entity_id) REFERENCES entities(id)
                )
            """))

            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    file_path TEXT,
                    category TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """))

            conn.execute(text("""
                INSERT OR IGNORE INTO system_info (key, value)
                VALUES ('initialized', 'true')
            """))

            conn.execute(text("""
                INSERT OR REPLACE INTO system_info (key, value)
                VALUES ('database_version', '0.3.0')
            """))

        return True

    def log_action(self, action: str, details: str = "") -> None:
        with self.engine.begin() as conn:
            conn.execute(
                text("INSERT INTO audit_log (action, details) VALUES (:action, :details)"),
                {"action": action, "details": details},
            )

    def get_system_info(self) -> dict:
        with self.engine.begin() as conn:
            rows = conn.execute(text("SELECT key, value FROM system_info")).fetchall()
            return {row[0]: row[1] for row in rows}
