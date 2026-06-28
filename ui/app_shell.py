import customtkinter as ctk
from ui.theme import COLORS

class SonierShell(ctk.CTk):
    def __init__(self, state):
        super().__init__()
        self.app_state = state

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=230, corner_radius=0, fg_color=COLORS["sidebar"])
        self.sidebar.grid(row=0, column=0, sticky="nsw")
        self.sidebar.grid_propagate(False)

        self.content = ctk.CTkFrame(self, fg_color=COLORS["content"])
        self.content.grid(row=0, column=1, sticky="nsew")

        self.build_sidebar()
        self.show_dashboard()

    def build_sidebar(self):
        ctk.CTkLabel(
            self.sidebar,
            text="SonierOS",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=22, pady=(28, 6))

        ctk.CTkLabel(
            self.sidebar,
            text="Private Business OS",
            font=("Segoe UI", 12),
            text_color="#8fa3b3"
        ).pack(anchor="w", padx=22, pady=(0, 24))

        pages = [
            "Dashboard",
            "Blockchain",
            "Assets",
            "Documents",
            "Trusts",
            "Accounting",
            "Certificates",
            "Settings",
            "About",
        ]

        for page in pages:
            ctk.CTkButton(
                self.sidebar,
                text=page,
                command=lambda p=page: self.navigate(p),
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color=COLORS["sidebar_hover"],
                text_color="#dce7ef",
                anchor="w",
                font=("Segoe UI", 14),
            ).pack(fill="x", padx=14, pady=4)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def navigate(self, page):
        if page == "Dashboard":
            self.show_dashboard()
        else:
            self.show_placeholder(page)

    def page_header(self, title, subtitle):
        ctk.CTkLabel(
            self.content,
            text=title,
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=34, pady=(30, 4))

        ctk.CTkLabel(
            self.content,
            text=subtitle,
            font=("Segoe UI", 14),
            text_color=COLORS["muted"]
        ).pack(anchor="w", padx=34, pady=(0, 22))

    def make_card(self, parent, title, value, note):
        card = ctk.CTkFrame(parent, corner_radius=16, fg_color=COLORS["card"])
        card.pack(side="left", expand=True, fill="both", padx=10, pady=10)

        ctk.CTkLabel(card, text=title, font=("Segoe UI", 14), text_color=COLORS["muted"]).pack(anchor="w", padx=22, pady=(20, 4))
        ctk.CTkLabel(card, text=value, font=("Segoe UI", 24, "bold"), text_color=COLORS["text"]).pack(anchor="w", padx=22)
        ctk.CTkLabel(card, text=note, font=("Segoe UI", 12), text_color=COLORS["muted"]).pack(anchor="w", padx=22, pady=(6, 20))

    def show_dashboard(self):
        self.clear_content()
        self.page_header("Dashboard", "SonierOS Core Application Shell")

        cards = ctk.CTkFrame(self.content, fg_color="transparent")
        cards.pack(fill="x", padx=24)

        self.make_card(cards, "Database", self.app_state.database_status(), "SQLite local database.")
        self.make_card(cards, "Plugins", str(self.app_state.plugins_loaded), "Plugin folders discovered.")
        self.make_card(cards, "Blockchain", self.app_state.blockchain_status(), "Coming in next release.")

        box = ctk.CTkTextbox(self.content, fg_color=COLORS["card"], text_color=COLORS["text"])
        box.pack(fill="both", expand=True, padx=34, pady=24)
        box.insert("1.0", "SonierOS v0.2-alpha loaded successfully.\n\nNext: blockchain plugin.")
        box.configure(state="disabled")

    def show_placeholder(self, page):
        self.clear_content()
        self.page_header(page, f"{page} module coming soon.")

        box = ctk.CTkFrame(self.content, fg_color=COLORS["card"], corner_radius=16)
        box.pack(fill="both", expand=True, padx=34, pady=24)

        ctk.CTkLabel(
            box,
            text=f"{page} will be built as a SonierOS plugin.",
            font=("Segoe UI", 22, "bold"),
            text_color=COLORS["text"]
        ).pack(expand=True)
