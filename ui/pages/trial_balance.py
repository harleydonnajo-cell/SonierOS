from tkinter import ttk

import customtkinter as ctk

from services.ledger_service import LedgerService
from ui.pages.base import PageBase
from ui.theme import COLORS


class TrialBalancePage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Trial Balance",
            subtitle="Verify that posted debits equal posted credits.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins

        self.ledger_service = LedgerService(database)

        self.build()
        self.refresh_trial_balance()

    def build(self):
        self.header()

        table_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        table_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

        self.configure_table_style()

        columns = ("account", "type", "normal", "debit", "credit")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", style="Trial.Treeview")

        self.tree.heading("account", text="Account")
        self.tree.heading("type", text="Type")
        self.tree.heading("normal", text="Normal Balance")
        self.tree.heading("debit", text="Debit Balance")
        self.tree.heading("credit", text="Credit Balance")

        self.tree.column("account", width=300, anchor="w")
        self.tree.column("type", width=150, anchor="w")
        self.tree.column("normal", width=150, anchor="w")
        self.tree.column("debit", width=150, anchor="e")
        self.tree.column("credit", width=150, anchor="e")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=16)
        scrollbar.pack(side="right", fill="y", padx=(0, 16), pady=16)

        footer = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        footer.pack(fill="x", padx=28, pady=(0, 20))

        self.status_label = ctk.CTkLabel(
            footer,
            text="Trial Balance",
            font=("Segoe UI", 16, "bold"),
            text_color=COLORS["text"],
        )
        self.status_label.pack(side="left", padx=18, pady=16)

        ctk.CTkButton(
            footer,
            text="Refresh",
            command=self.refresh_trial_balance,
            width=90,
        ).pack(side="right", padx=18, pady=16)

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Trial.Treeview",
            background="#ffffff",
            foreground="#111827",
            rowheight=34,
            fieldbackground="#ffffff",
            borderwidth=0,
            font=("Segoe UI", 10),
        )

        style.configure(
            "Trial.Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#f3f4f6",
            foreground="#111827",
        )

        style.map(
            "Trial.Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "#ffffff")],
        )

    def refresh_trial_balance(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        result = self.ledger_service.get_trial_balance()

        for row in result["rows"]:
            self.tree.insert(
                "",
                "end",
                iid=row["account_id"],
                values=(
                    row["account_name"],
                    row["account_type"],
                    row["normal_balance"],
                    f"{row['debit_balance']:,.2f}",
                    f"{row['credit_balance']:,.2f}",
                ),
            )

        status = "BALANCED" if result["balanced"] else "OUT OF BALANCE"
        self.status_label.configure(
            text=(
                f"Debits: {result['total_debits']:,.2f}    "
                f"Credits: {result['total_credits']:,.2f}    "
                f"Status: {status}"
            )
        )
