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
