import customtkinter as ctk

from services.account_service import AccountService
from services.entity_service import EntityService
from services.journal_service import JournalService
from services.reporting_service import ReportingService
from ui.pages.base import PageBase
from ui.theme import COLORS


class DashboardPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Dashboard",
            subtitle="SonierOS Professional Edition v0.8.0 is active.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins

        self.entity_service = EntityService(database)
        self.account_service = AccountService(database)
        self.journal_service = JournalService(database)
        self.reporting_service = ReportingService(database)

        self.build()

    def build(self):
        self.header()

        card_row = ctk.CTkFrame(self, fg_color="transparent")
        card_row.pack(fill="x", padx=18)

        entity_count = self.entity_service.count_entities()
        account_count = self.account_service.count_accounts()
        journal_count = self.journal_service.count_journal_entries()
        summary = self.reporting_service.financial_summary()

        self.make_card(card_row, "Assets", f"{summary['assets']:,.2f}", "Posted asset balance")
        self.make_card(card_row, "Liabilities", f"{summary['liabilities']:,.2f}", "Posted liability balance")
        self.make_card(card_row, "Net Income", f"{summary['net_income']:,.2f}", "Income minus expenses")
        self.make_card(card_row, "Records", f"{entity_count}/{account_count}/{journal_count}", "Entities / Accounts / Journal")

        workspace = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=16)
        workspace.pack(fill="both", expand=True, padx=28, pady=24)

        ctk.CTkLabel(workspace, text="SonierOS v0.8.0 Financial Reporting", font=("Segoe UI", 22, "bold"), text_color=COLORS["text"]).pack(anchor="w", padx=24, pady=(24, 8))

        notes = (
            "Financial reporting is now active.\n\n"
            "Available now:\n"
            "• Balance Sheet\n"
            "• Income Statement\n"
            "• Financial Summary\n"
            "• General Ledger\n"
            "• Trial Balance\n"
            "• Posted journal data flows into reports\n\n"
            "Next build: Trust Management Foundation."
        )

        textbox = ctk.CTkTextbox(workspace, fg_color=COLORS["surface"], text_color=COLORS["text"], font=("Segoe UI", 14), wrap="word")
        textbox.pack(fill="both", expand=True, padx=24, pady=(0, 24))
        textbox.insert("1.0", notes)
        textbox.configure(state="disabled")

    def make_card(self, parent, title, value, note):
        card = ctk.CTkFrame(parent, corner_radius=16, fg_color=COLORS["card"])
        card.pack(side="left", expand=True, fill="both", padx=10, pady=10)

        ctk.CTkLabel(card, text=title, font=("Segoe UI", 13), text_color=COLORS["muted"]).pack(anchor="w", padx=18, pady=(18, 4))
        ctk.CTkLabel(card, text=value, font=("Segoe UI", 20, "bold"), text_color=COLORS["text"]).pack(anchor="w", padx=18)
        ctk.CTkLabel(card, text=note, font=("Segoe UI", 12), text_color=COLORS["muted"]).pack(anchor="w", padx=18, pady=(6, 18))
