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
