import customtkinter as ctk
from services.entity_service import EntityService
from ui.pages.base import PageBase
from ui.theme import COLORS


class DashboardPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Dashboard",
            subtitle="SonierOS Professional Edition v0.4.2 business foundation is active.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins
        self.entity_service = EntityService(database)
        self.build()

    def build(self):
        self.header()

        card_row = ctk.CTkFrame(self, fg_color="transparent")
        card_row.pack(fill="x", padx=18)

        entity_count = self.entity_service.count_entities()

        self.make_card(card_row, "Entities", str(entity_count), "Business records")
        self.make_card(card_row, "Database", self.app_state.database_status(), "SQLite ORM initialized")
        self.make_card(card_row, "Plugins", str(self.app_state.plugins_loaded), "Plugin folders discovered")
        self.make_card(card_row, "Status", self.app_state.status_message, "System message")

        workspace = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=16)
        workspace.pack(fill="both", expand=True, padx=28, pady=24)

        ctk.CTkLabel(
            workspace,
            text="Version 0.4.2 Release Notes",
            font=("Segoe UI", 22, "bold"),
            text_color=COLORS["text"],
        ).pack(anchor="w", padx=24, pady=(24, 8))

        notes = (
            "SonierOS v0.4.2 introduces the first usable business module: Entity Manager.\n\n"
            "Active foundation:\n"
            "• SQLAlchemy ORM database models\n"
            "• Repository layer\n"
            "• Service layer\n"
            "• Entity Manager page\n"
            "• Add, edit, delete, search, and filter entities\n"
            "• Live dashboard entity count\n\n"
            "Next release: v0.4.3 — Chart of Accounts."
        )

        textbox = ctk.CTkTextbox(
            workspace,
            fg_color=COLORS["surface"],
            text_color=COLORS["text"],
            font=("Segoe UI", 14),
            wrap="word",
        )
        textbox.pack(fill="both", expand=True, padx=24, pady=(0, 24))
        textbox.insert("1.0", notes)
        textbox.configure(state="disabled")

    def make_card(self, parent, title, value, note):
        card = ctk.CTkFrame(parent, corner_radius=16, fg_color=COLORS["card"])
        card.pack(side="left", expand=True, fill="both", padx=10, pady=10)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 13),
            text_color=COLORS["muted"],
        ).pack(anchor="w", padx=18, pady=(18, 4))

        ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 22, "bold"),
            text_color=COLORS["text"],
        ).pack(anchor="w", padx=18)

        ctk.CTkLabel(
            card,
            text=note,
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        ).pack(anchor="w", padx=18, pady=(6, 18))
