from pathlib import Path

APP_NAME = "SonierOS"
APP_VERSION = "0.1.0-alpha"
OWNER_NAME = "Wendy Sonier"

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
DATABASE_PATH = DATA_DIR / "sonieros.db"
LOG_FILE = LOG_DIR / "sonieros.log"

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 850
MIN_WINDOW_WIDTH = 1200
MIN_WINDOW_HEIGHT = 750

LOCAL_MODE = True