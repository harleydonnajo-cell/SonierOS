import customtkinter as ctk

from config import WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT
from ui.theme import COLORS, apply_theme
from ui.components.sidebar import Sidebar
from ui.components.toolbar import Toolbar
from ui.components.statusbar import StatusBar
from ui.pages.dashboard import DashboardPage
from ui.pages.entities import EntitiesPage
from ui.pages.accounts import AccountsPage
from ui.pages.journal import JournalPage
from ui.pages.ledger import LedgerPage
from ui.pages.trial_balance import TrialBalancePage
from ui.pages.financial_reports import FinancialReportsPage
from ui.pages.placeholder import PlaceholderPage
from ui.pages.settings import SettingsPage
from ui.pages.about import AboutPage


class SonierShell(ctk.CTk):
    def __init__(self, state, settings, database, plugins, logger):
        super().__init__()

        self.app_state = state
        self.settings = settings
        self.database = database
        self.plugins = plugins
        self.logger = logger
        self.current_page = None

        self.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.sidebar = Sidebar(self, on_navigation=self.navigate)
        self.sidebar.grid(row=0, column=0, rowspan=3, sticky="nsew")

        self.toolbar = Toolbar(self, on_search=self.handle_search, on_theme_change=self.change_theme)
        self.toolbar.grid(row=0, column=1, sticky="ew", padx=12, pady=(12, 6))

        self.content = ctk.CTkFrame(self, fg_color=COLORS["content"], corner_radius=0)
        self.content.grid(row=1, column=1, sticky="nsew", padx=12, pady=6)

        self.statusbar = StatusBar(self)
        self.statusbar.grid(row=2, column=1, sticky="ew", padx=12, pady=(6, 12))

        self.pages = {
            "Dashboard": DashboardPage,
            "Entities": EntitiesPage,
            "Accounts": AccountsPage,
            "Journal": JournalPage,
            "Ledger": LedgerPage,
            "Trial Balance": TrialBalancePage,
            "Financial Reports": FinancialReportsPage,
            "Accounting": PlaceholderPage,
            "Assets": PlaceholderPage,
            "Documents": PlaceholderPage,
            "Trusts": PlaceholderPage,
            "Blockchain": PlaceholderPage,
            "Certificates": PlaceholderPage,
            "Settings": SettingsPage,
            "About": AboutPage,
        }

        self.navigate(self.settings.get("last_page", "Dashboard"))

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def navigate(self, page_name):
        if page_name not in self.pages:
            page_name = "Dashboard"

        self.clear_content()
        self.app_state.current_page = page_name
        self.settings.set("last_page", page_name)

        page_class = self.pages[page_name]

        if page_class == PlaceholderPage:
            self.current_page = page_class(self.content, page_name=page_name, app_state=self.app_state, plugins=self.plugins)
        else:
            self.current_page = page_class(self.content, app_state=self.app_state, settings=self.settings, database=self.database, plugins=self.plugins)

        self.current_page.pack(fill="both", expand=True)
        self.toolbar.set_title(page_name)
        self.statusbar.set_status(f"Opened {page_name}")

        if hasattr(self.sidebar, "set_active"):
            self.sidebar.set_active(page_name)

        self.logger.info("Navigated to %s", page_name)

    def handle_search(self, query):
        query = query.strip()

        if not query:
            if self.current_page and hasattr(self.current_page, "apply_search"):
                self.current_page.apply_search("")
            self.statusbar.set_status("Search cleared")
            return

        if self.current_page and hasattr(self.current_page, "apply_search"):
            self.current_page.apply_search(query)
            self.statusbar.set_status(f"Search applied: {query}")
        else:
            self.statusbar.set_status(f"Search: {query}")

    def change_theme(self, theme):
        apply_theme(theme)
        self.settings.set("theme", theme)
        current_page_name = self.app_state.current_page or "Dashboard"
        self.statusbar.set_status(f"Theme changed to {theme}")
        self.navigate(current_page_name)
