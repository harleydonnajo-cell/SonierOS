import customtkinter as ctk
from ui.theme import COLORS


class StatusBar(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, height=38, fg_color=COLORS["statusbar"], corner_radius=12)

        self.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            self,
            text="Ready",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        )
        self.status_label.grid(row=0, column=0, padx=14, pady=8, sticky="w")

    def set_status(self, message):
        self.status_label.configure(text=str(message))