from config import APP_NAME, APP_EDITION, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT
from core.app_state import AppState
from core.database import DatabaseManager
from core.logger import setup_logger
from core.plugin_manager import PluginManager
from core.settings_manager import SettingsManager
from ui.app_shell import SonierShell
from ui.theme import apply_theme


def main():
    settings = SettingsManager()
    apply_theme(settings.get("theme", "Light"))

    logger = setup_logger()
    logger.info("Starting %s %s %s", APP_NAME, APP_EDITION, APP_VERSION)

    state = AppState()
    state.status_message = "SonierOS Professional Edition ready."

    database = DatabaseManager()
    state.database_connected = database.initialize()

    plugins = PluginManager()
    discovered_plugins = plugins.discover_plugins()
    state.plugins_loaded = len(discovered_plugins)

    app = SonierShell(
        state=state,
        settings=settings,
        database=database,
        plugins=plugins,
        logger=logger,
    )

    app.title(f"{APP_NAME} {APP_EDITION} {APP_VERSION}")
    app.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    app.mainloop()


if __name__ == "__main__":
    main()
