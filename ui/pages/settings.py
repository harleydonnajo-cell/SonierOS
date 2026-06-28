import customtkinter as ctk
from ui.pages.base import PageBase
from ui.theme import COLORS


class SettingsPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Settings",
            subtitle="Manage SonierOS desktop preferences.",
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

        ctk.CTkLabel(
            panel,
            text="Application Settings",
            font=("Segoe UI", 22, "bold"),
            text_color=COLORS["text"],
        ).pack(anchor="w", padx=24, pady=(24, 12))

        current_theme = self.settings.get("theme", "Light")

        ctk.CTkLabel(
            panel,
            text=f"Current theme: {current_theme}",
            font=("Segoe UI", 14),
            text_color=COLORS["muted"],
        ).pack(anchor="w", padx=24, pady=8)

        ctk.CTkLabel(
            panel,
            text="Settings are saved in data/settings.json.",
            font=("Segoe UI", 14),
            text_color=COLORS["muted"],
        ).pack(anchor="w", padx=24, pady=8)
