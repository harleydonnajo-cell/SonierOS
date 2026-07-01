from tkinter import ttk

import customtkinter as ctk

from services.reporting_service import ReportingService
from ui.pages.base import PageBase
from ui.theme import COLORS


class FinancialReportsPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Financial Reports",
            subtitle="Balance Sheet, Income Statement, and financial summary from posted journal data.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins
        self.reporting_service = ReportingService(database)
        self.current_report = "Balance Sheet"

        self.build()
        self.show_balance_sheet()

    def build(self):
        self.header()

        action_bar = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        action_bar.pack(fill="x", padx=28, pady=(0, 16))

        ctk.CTkButton(action_bar, text="Balance Sheet", command=self.show_balance_sheet, height=36, width=150).pack(side="left", padx=(14, 8), pady=14)
        ctk.CTkButton(action_bar, text="Income Statement", command=self.show_income_statement, height=36, width=170).pack(side="left", padx=8, pady=14)
        ctk.CTkButton(action_bar, text="Financial Summary", command=self.show_summary, height=36, width=170).pack(side="left", padx=8, pady=14)
        ctk.CTkButton(action_bar, text="Refresh", command=self.refresh_current, height=36, width=100).pack(side="right", padx=14, pady=14)

        self.report_title = ctk.CTkLabel(self, text="", font=("Segoe UI", 22, "bold"), text_color=COLORS["text"])
        self.report_title.pack(anchor="w", padx=28, pady=(0, 8))

        self.report_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        self.report_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

    def clear_report(self):
        for widget in self.report_frame.winfo_children():
            widget.destroy()

    def refresh_current(self):
        if self.current_report == "Balance Sheet":
            self.show_balance_sheet()
        elif self.current_report == "Income Statement":
            self.show_income_statement()
        else:
            self.show_summary()

    def show_balance_sheet(self):
        self.current_report = "Balance Sheet"
        self.clear_report()
        self.report_title.configure(text="Balance Sheet")

        data = self.reporting_service.balance_sheet()
        self.make_section("Assets", data["assets"], data["total_assets"])
        self.make_section("Liabilities", data["liabilities"], data["total_liabilities"])
        self.make_section("Equity", data["equity"], data["total_equity"])

        status = "BALANCED" if data["balanced"] else "OUT OF BALANCE"
        self.make_total_label(
            f"Assets: {data['total_assets']:,.2f}    "
            f"Liabilities + Equity: {(data['total_liabilities'] + data['total_equity']):,.2f}    "
            f"Status: {status}"
        )

    def show_income_statement(self):
        self.current_report = "Income Statement"
        self.clear_report()
        self.report_title.configure(text="Income Statement")

        data = self.reporting_service.income_statement()
        self.make_section("Income", data["income"], data["total_income"])
        self.make_section("Expenses", data["expenses"], data["total_expenses"])
        self.make_total_label(f"Net Income: {data['net_income']:,.2f}")

    def show_summary(self):
        self.current_report = "Financial Summary"
        self.clear_report()
        self.report_title.configure(text="Financial Summary")

        summary = self.reporting_service.financial_summary()

        grid = ctk.CTkFrame(self.report_frame, fg_color="transparent")
        grid.pack(fill="x", padx=20, pady=20)

        cards = [
            ("Assets", summary["assets"]),
            ("Liabilities", summary["liabilities"]),
            ("Equity", summary["equity"]),
            ("Income", summary["income"]),
            ("Expenses", summary["expenses"]),
            ("Net Income", summary["net_income"]),
        ]

        for index, (title, value) in enumerate(cards):
            card = ctk.CTkFrame(grid, fg_color=COLORS["surface"], corner_radius=12)
            card.grid(row=index // 3, column=index % 3, padx=10, pady=10, sticky="nsew")

            ctk.CTkLabel(card, text=title, font=("Segoe UI", 13), text_color=COLORS["muted"]).pack(anchor="w", padx=16, pady=(14, 4))
            ctk.CTkLabel(card, text=f"{value:,.2f}", font=("Segoe UI", 22, "bold"), text_color=COLORS["text"]).pack(anchor="w", padx=16, pady=(0, 14))

        for column in range(3):
            grid.grid_columnconfigure(column, weight=1)

    def make_section(self, title, rows, total):
        section = ctk.CTkFrame(self.report_frame, fg_color="transparent")
        section.pack(fill="x", padx=20, pady=(16, 0))

        ctk.CTkLabel(section, text=title, font=("Segoe UI", 18, "bold"), text_color=COLORS["text"]).pack(anchor="w", pady=(0, 8))

        tree = ttk.Treeview(
            section,
            columns=("account", "type", "amount"),
            show="headings",
            height=max(2, min(8, len(rows) + 1)),
        )

        tree.heading("account", text="Account")
        tree.heading("type", text="Type")
        tree.heading("amount", text="Amount")
        tree.column("account", width=380, anchor="w")
        tree.column("type", width=180, anchor="w")
        tree.column("amount", width=180, anchor="e")

        for index, row in enumerate(rows):
            tree.insert("", "end", iid=f"{title}-{index}", values=(row["account_name"], row["account_type"], f"{row['amount']:,.2f}"))

        tree.pack(fill="x")

        ctk.CTkLabel(section, text=f"Total {title}: {total:,.2f}", font=("Segoe UI", 14, "bold"), text_color=COLORS["text"]).pack(anchor="e", pady=(8, 0))

    def make_total_label(self, text):
        ctk.CTkLabel(self.report_frame, text=text, font=("Segoe UI", 16, "bold"), text_color=COLORS["text"]).pack(anchor="e", padx=24, pady=20)
