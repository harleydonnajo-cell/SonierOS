from pathlib import Path

FOLDERS = [
    "core",
    "ui",
    "ui/widgets",
    "plugins",
    "plugins/blockchain",
    "plugins/assets",
    "plugins/documents",
    "plugins/accounting",
    "plugins/trusts",
    "plugins/certificates",
    "resources",
    "resources/icons",
    "resources/images",
    "resources/themes",
    "data",
    "logs",
]

FILES = {
    "config.py": "# SonierOS configuration\nAPP_NAME = 'SonierOS'\nAPP_VERSION = '0.1.0'\n",
    "core/__init__.py": "",
    "ui/__init__.py": "",
    "plugins/__init__.py": "",
    "plugins/blockchain/__init__.py": "",
    "plugins/assets/__init__.py": "",
    "plugins/documents/__init__.py": "",
    "plugins/accounting/__init__.py": "",
    "plugins/trusts/__init__.py": "",
    "plugins/certificates/__init__.py": "",
}


def main():
    root = Path.cwd()

    for folder in FOLDERS:
        (root / folder).mkdir(parents=True, exist_ok=True)

    for file_path, content in FILES.items():
        path = root / file_path
        if not path.exists():
            path.write_text(content, encoding="utf-8")

    print("SonierOS project structure created successfully.")


if __name__ == "__main__":
    main()