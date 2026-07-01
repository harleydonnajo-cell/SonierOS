import tkinter as tk
from tkinter import ttk

import customtkinter as ctk

from services.account_service import AccountService
from services.ledger_service import LedgerService
from ui.pages.base import PageBase
from ui.theme import COLORS


class LedgerPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="General Ledger",
            subtitle="View posted journal activity and running balances by account.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins

        self.ledger_service = LedgerService(database)
        self.account_service = AccountService(database)

        self.search_var = tk.StringVar()
        self.account_var = tk.StringVar(value="All")

        self.account_lookup = {"All": None}

        self.build()
        self.refresh_ledger()

    def build(self):
        self.header()

        action_bar = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        action_bar.pack(fill="x", padx=28, pady=(0, 16))
        action_bar.grid_columnconfigure(1, weight=1)

        self.load_accounts()

        self.account_filter = ctk.CTkOptionMenu(
            action_bar,
            values=list(self.account_lookup.keys()),
            variable=self.account_var,
            command=lambda value: self.refresh_ledger(),
            width=220,
        )
        self.account_filter.grid(row=0, column=0, padx=14, pady=14, sticky="w")

        self.search_entry = ctk.CTkEntry(
            action_bar,
            textvariable=self.search_var,
            placeholder_text="Search ledger...",
            height=36,
        )
        self.search_entry.grid(row=0, column=1, padx=14, pady=14, sticky="ew")
        self.search_entry.bind("<Return>", lambda event: self.refresh_ledger())

        ctk.CTkButton(
            action_bar,
            text="Search",
            command=self.refresh_ledger,
            height=36,
            width=90,
        ).grid(row=0, column=2, padx=(0, 14), pady=14, sticky="e")

        table_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        table_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

        self.configure_table_style()

        columns = ("date", "account", "type", "reference", "memo", "debit", "credit", "balance")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", style="Ledger.Treeview")

        self.tree.heading("date", text="Date")
        self.tree.heading("account", text="Account")
        self.tree.heading("type", text="Type")
        self.tree.heading("reference", text="Reference")
        self.tree.heading("memo", text="Memo")
        self.tree.heading("debit", text="Debit")
        self.tree.heading("credit", text="Credit")
        self.tree.heading("balance", text="Running Balance")

        self.tree.column("date", width=110, anchor="w")
        self.tree.column("account", width=220, anchor="w")
        self.tree.column("type", width=120, anchor="w")
        self.tree.column("reference", width=130, anchor="w")
        self.tree.column("memo", width=260, anchor="w")
        self.tree.column("debit", width=110, anchor="e")
        self.tree.column("credit", width=110, anchor="e")
        self.tree.column("balance", width=140, anchor="e")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=16)
        scrollbar.pack(side="right", fill="y", padx=(0, 16), pady=16)

        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=28, pady=(0, 20))

        self.count_label = ctk.CTkLabel(
            footer,
            text="0 ledger rows",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        )
        self.count_label.pack(side="left")

        ctk.CTkButton(
            footer,
            text="Refresh",
            command=self.refresh_ledger,
            width=90,
        ).pack(side="right", padx=(8, 0))

    def load_accounts(self):
        self.account_lookup = {"All": None}
        accounts = self.account_service.list_accounts(status="Active")

        for account in accounts:
            label = f"{account.name} ({account.account_type})"
            self.account_lookup[label] = account.id

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Ledger.Treeview",
            background="#ffffff",
            foreground="#111827",
            rowheight=34,
            fieldbackground="#ffffff",
            borderwidth=0,
            font=("Segoe UI", 10),
        )

        style.configure(
            "Ledger.Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#f3f4f6",
            foreground="#111827",
        )

        style.map(
            "Ledger.Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "#ffffff")],
        )

    def refresh_ledger(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        selected_account = self.account_var.get()
        account_id = self.account_lookup.get(selected_account)

        rows = self.ledger_service.get_general_ledger(account_id=account_id)

        query = self.search_var.get().strip().lower()
        if query:
            rows = [
                row for row in rows
                if query in row["account_name"].lower()
                or query in row["account_type"].lower()
                or query in row["reference"].lower()
                or query in row["memo"].lower()
            ]

        for index, row in enumerate(rows):
            self.tree.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    row["date"].strftime("%Y-%m-%d"),
                    row["account_name"],
                    row["account_type"],
                    row["reference"],
                    row["memo"],
                    f"{row['debit']:,.2f}",
                    f"{row['credit']:,.2f}",
                    f"{row['running_balance']:,.2f}",
                ),
            )

        self.count_label.configure(text=f"{len(rows)} ledger rows")

    def apply_search(self, query):
        self.search_var.set(query)
        self.refresh_ledger()
