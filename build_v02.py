from pathlib import Path

files = {
"main.py": r'''
import customtkinter as ctk
from config import APP_NAME, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT
from core.app_state import AppState
from core.database import DatabaseManager
from core.logger import setup_logger
from core.plugin_manager import PluginManager
from ui.app_shell import SonierShell
from ui.theme import apply_theme

def main():
    apply_theme()
    logger = setup_logger()
    state = AppState()

    db = DatabaseManager()
    state.database_connected = db.initialize()

    plugins = PluginManager()
    state.plugins_loaded = len(plugins.discover_plugins())

    logger.info("SonierOS started.")

    app = SonierShell(state)
    app.title(f"{APP_NAME} {APP_VERSION}")
    app.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    app.mainloop()

if __name__ == "__main__":
    main()
''',

"config.py": r'''
from pathlib import Path

APP_NAME = "SonierOS"
APP_VERSION = "v0.2-alpha"

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"

DATABASE_PATH = DATA_DIR / "sonieros.db"
LOG_FILE = LOG_DIR / "sonieros.log"

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 850
''',

"core/logger.py": r'''
import logging
from config import LOG_DIR, LOG_FILE

def setup_logger():
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("SonierOS")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
''',

"core/database.py": r'''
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
''',

"core/plugin_manager.py": r'''
from pathlib import Path

class PluginManager:
    def __init__(self, plugin_dir="plugins"):
        self.plugin_dir = Path(plugin_dir)

    def discover_plugins(self):
        if not self.plugin_dir.exists():
            return []

        return [
            folder.name
            for folder in self.plugin_dir.iterdir()
            if folder.is_dir() and not folder.name.startswith("__")
        ]
''',

"ui/theme.py": r'''
import customtkinter as ctk

def apply_theme():
    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")

COLORS = {
    "sidebar": "#111820",
    "sidebar_hover": "#24313d",
    "content": "#f4f6f8",
    "card": "#ffffff",
    "text": "#111827",
    "muted": "#6b7280",
}
''',

"ui/app_shell.py": r'''
import customtkinter as ctk
from ui.theme import COLORS

class SonierShell(ctk.CTk):
    def __init__(self, state):
        super().__init__()
        self.state = state

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=230, corner_radius=0, fg_color=COLORS["sidebar"])
        self.sidebar.grid(row=0, column=0, sticky="nsw")
        self.sidebar.grid_propagate(False)

        self.content = ctk.CTkFrame(self, fg_color=COLORS["content"])
        self.content.grid(row=0, column=1, sticky="nsew")

        self.build_sidebar()
        self.show_dashboard()

    def build_sidebar(self):
        ctk.CTkLabel(
            self.sidebar,
            text="SonierOS",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=22, pady=(28, 6))

        ctk.CTkLabel(
            self.sidebar,
            text="Private Business OS",
            font=("Segoe UI", 12),
            text_color="#8fa3b3"
        ).pack(anchor="w", padx=22, pady=(0, 24))

        pages = [
            "Dashboard",
            "Blockchain",
            "Assets",
            "Documents",
            "Trusts",
            "Accounting",
            "Certificates",
            "Settings",
            "About",
        ]

        for page in pages:
            ctk.CTkButton(
                self.sidebar,
                text=page,
                command=lambda p=page: self.navigate(p),
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color=COLORS["sidebar_hover"],
                text_color="#dce7ef",
                anchor="w",
                font=("Segoe UI", 14),
            ).pack(fill="x", padx=14, pady=4)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def navigate(self, page):
        if page == "Dashboard":
            self.show_dashboard()
        else:
            self.show_placeholder(page)

    def page_header(self, title, subtitle):
        ctk.CTkLabel(
            self.content,
            text=title,
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=34, pady=(30, 4))

        ctk.CTkLabel(
            self.content,
            text=subtitle,
            font=("Segoe UI", 14),
            text_color=COLORS["muted"]
        ).pack(anchor="w", padx=34, pady=(0, 22))

    def make_card(self, parent, title, value, note):
        card = ctk.CTkFrame(parent, corner_radius=16, fg_color=COLORS["card"])
        card.pack(side="left", expand=True, fill="both", padx=10, pady=10)

        ctk.CTkLabel(card, text=title, font=("Segoe UI", 14), text_color=COLORS["muted"]).pack(anchor="w", padx=22, pady=(20, 4))
        ctk.CTkLabel(card, text=value, font=("Segoe UI", 24, "bold"), text_color=COLORS["text"]).pack(anchor="w", padx=22)
        ctk.CTkLabel(card, text=note, font=("Segoe UI", 12), text_color=COLORS["muted"]).pack(anchor="w", padx=22, pady=(6, 20))

    def show_dashboard(self):
        self.clear_content()
        self.page_header("Dashboard", "SonierOS Core Application Shell")

        cards = ctk.CTkFrame(self.content, fg_color="transparent")
        cards.pack(fill="x", padx=24)

        self.make_card(cards, "Database", self.state.database_status(), "SQLite local database.")
        self.make_card(cards, "Plugins", str(self.state.plugins_loaded), "Plugin folders discovered.")
        self.make_card(cards, "Blockchain", self.state.blockchain_status(), "Coming in next release.")

        box = ctk.CTkTextbox(self.content, fg_color=COLORS["card"], text_color=COLORS["text"])
        box.pack(fill="both", expand=True, padx=34, pady=24)
        box.insert("1.0", "SonierOS v0.2-alpha loaded successfully.\n\nNext: blockchain plugin.")
        box.configure(state="disabled")

    def show_placeholder(self, page):
        self.clear_content()
        self.page_header(page, f"{page} module coming soon.")

        box = ctk.CTkFrame(self.content, fg_color=COLORS["card"], corner_radius=16)
        box.pack(fill="both", expand=True, padx=34, pady=24)

        ctk.CTkLabel(
            box,
            text=f"{page} will be built as a SonierOS plugin.",
            font=("Segoe UI", 22, "bold"),
            text_color=COLORS["text"]
        ).pack(expand=True)
'''
}

for path, content in files.items():
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content.strip() + "\n", encoding="utf-8")

print("SonierOS v0.2-alpha written.")
