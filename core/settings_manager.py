import json
from config import SETTINGS_PATH, DEFAULT_THEME, DEFAULT_COLOR_THEME


class SettingsManager:
    def __init__(self):
        self.settings_path = SETTINGS_PATH
        self.settings = {
            "theme": DEFAULT_THEME,
            "color_theme": DEFAULT_COLOR_THEME,
            "sidebar_collapsed": False,
            "last_page": "Dashboard",
        }
        self.load()

    def load(self):
        self.settings_path.parent.mkdir(parents=True, exist_ok=True)

        if self.settings_path.exists():
            try:
                saved = json.loads(self.settings_path.read_text(encoding="utf-8"))
                self.settings.update(saved)
            except Exception:
                self.save()
        else:
            self.save()

    def save(self):
        self.settings_path.parent.mkdir(parents=True, exist_ok=True)
        self.settings_path.write_text(
            json.dumps(self.settings, indent=4),
            encoding="utf-8",
        )

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def set(self, key, value):
        self.settings[key] = value
        self.save()
