from pathlib import Path

APP_NAME = "SonierOS"
APP_EDITION = "Professional Edition"
APP_VERSION = "v0.4.2"

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
PLUGIN_DIR = BASE_DIR / "plugins"
DOCS_DIR = BASE_DIR / "docs"
RESOURCES_DIR = BASE_DIR / "resources"

DATABASE_PATH = DATA_DIR / "sonieros.db"
SETTINGS_PATH = DATA_DIR / "settings.json"
LOG_FILE = LOG_DIR / "sonieros.log"

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 850
WINDOW_MIN_WIDTH = 1100
WINDOW_MIN_HEIGHT = 700

DEFAULT_THEME = "Light"
DEFAULT_COLOR_THEME = "blue"
