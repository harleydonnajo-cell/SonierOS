import customtkinter as ctk
from config import APP_NAME, APP_EDITION, APP_VERSION
from ui.pages.base import PageBase
from ui.theme import COLORS


class AboutPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="About",
            subtitle="SonierOS commercial desktop application foundation.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins
        self.build()

    def build(self):
        self.header()

        panel = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=16)
        panel.pack(fill="both", expand=True, padx=28, pady=24)

        text = (
            f"{APP_NAME} {APP_EDITION}\n"
            f"Version: {APP_VERSION}\n\n"
            "Built as a modular private business operating system.\n\n"
            "Core systems:\n"
            "• Desktop shell\n"
            "• Plugin framework\n"
            "• SQLite database\n"
            "• Logging\n"
            "• Settings manager\n"
            "• Modular pages\n"
        )

        label = ctk.CTkLabel(
            panel,
            text=text,
            font=("Segoe UI", 16),
            justify="left",
            text_color=COLORS["text"],
        )
        label.pack(anchor="nw", padx=28, pady=28)
