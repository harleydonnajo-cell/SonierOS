import customtkinter as ctk
from ui.theme import COLORS


class PageBase(ctk.CTkFrame):
    def __init__(self, master, title, subtitle):
        super().__init__(master, fg_color=COLORS["content"], corner_radius=0)
        self.title = title
        self.subtitle = subtitle

    def header(self):
        ctk.CTkLabel(
            self,
            text=self.title,
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["text"],
        ).pack(anchor="w", padx=28, pady=(26, 4))

        ctk.CTkLabel(
            self,
            text=self.subtitle,
            font=("Segoe UI", 14),
            text_color=COLORS["muted"],
        ).pack(anchor="w", padx=28, pady=(0, 20))
