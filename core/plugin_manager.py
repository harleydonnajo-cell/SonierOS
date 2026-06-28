import json
from pathlib import Path
from config import PLUGIN_DIR


class PluginManager:
    def __init__(self, plugin_dir=None):
        self.plugin_dir = Path(plugin_dir) if plugin_dir else PLUGIN_DIR
        self.plugins = []

    def discover_plugins(self):
        self.plugin_dir.mkdir(parents=True, exist_ok=True)
        discovered = []

        for folder in self.plugin_dir.iterdir():
            if not folder.is_dir() or folder.name.startswith("__"):
                continue

            metadata_file = folder / "plugin.json"
            metadata = {
                "id": folder.name,
                "name": folder.name.title(),
                "version": "0.1.0",
                "description": "No description provided.",
                "path": str(folder),
            }

            if metadata_file.exists():
                try:
                    loaded = json.loads(metadata_file.read_text(encoding="utf-8"))
                    metadata.update(loaded)
                    metadata["id"] = folder.name
                    metadata["path"] = str(folder)
                except Exception as error:
                    metadata["description"] = f"Metadata error: {error}"

            discovered.append(metadata)

        self.plugins = discovered
        return self.plugins

    def get_plugins(self):
        return self.plugins
