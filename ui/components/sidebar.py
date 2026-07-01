import customtkinter as ctk
from ui.theme import COLORS


class Sidebar(ctk.CTkFrame):
    def __init__(self, master, on_navigation):
        super().__init__(master, width=240, corner_radius=0, fg_color=COLORS["sidebar"])

        self.on_navigation = on_navigation
        self.buttons = {}

        self.grid_propagate(False)
        self.build()

    def build(self):
        ctk.CTkLabel(
            self,
            text="SonierOS",
            font=("Segoe UI", 28, "bold"),
            text_color="white",
        ).pack(anchor="w", padx=22, pady=(28, 4))

        ctk.CTkLabel(
            self,
            text="Professional Edition",
            font=("Segoe UI", 12),
            text_color="#8fa3b3",
        ).pack(anchor="w", padx=22, pady=(0, 24))

        pages = [
            "Dashboard",
            "Entities",
            "Accounts",
            "Accounting",
            "Assets",
            "Documents",
            "Trusts",
            "Blockchain",
            "Certificates",
            "Settings",
            "About",
        ]

        for page in pages:
            button = ctk.CTkButton(
                self,
                text=page,
                command=lambda p=page: self.on_navigation(p),
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color=COLORS["sidebar_hover"],
                text_color="#dce7ef",
                anchor="w",
                font=("Segoe UI", 14),
            )
            button.pack(fill="x", padx=14, pady=4)
            self.buttons[page] = button

        ctk.CTkLabel(
            self,
            text="v0.5.0",
            font=("Segoe UI", 11),
            text_color="#6b7280",
        ).pack(side="bottom", anchor="w", padx=22, pady=18)

    def set_active(self, page_name):
        for page, button in self.buttons.items():
            if page == page_name:
                button.configure(fg_color=COLORS["accent"], text_color="white")
            else:
                button.configure(fg_color="transparent", text_color="#dce7ef")