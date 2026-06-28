import customtkinter as ctk
from ui.pages.base import PageBase
from ui.theme import COLORS


class PlaceholderPage(PageBase):
    def __init__(self, master, page_name, app_state, plugins):
        super().__init__(
            master,
            title=page_name,
            subtitle=f"{page_name} module is registered in the shell and ready for development.",
        )

        self.page_name = page_name
        self.app_state = app_state
        self.plugins = plugins
        self.build()

    def build(self):
        self.header()

        container = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=16)
        container.pack(fill="both", expand=True, padx=28, pady=24)

        ctk.CTkLabel(
            container,
            text=f"{self.page_name} Module",
            font=("Segoe UI", 26, "bold"),
            text_color=COLORS["text"],
        ).pack(pady=(80, 10))

        ctk.CTkLabel(
            container,
            text="This page is intentionally staged for a future plugin-backed release.",
            font=("Segoe UI", 14),
            text_color=COLORS["muted"],
        ).pack()
