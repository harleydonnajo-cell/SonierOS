import tkinter as tk
from tkinter import ttk, messagebox

import customtkinter as ctk

from services.account_service import AccountService
from services.entity_service import EntityService
from ui.dialogs.account_dialog import AccountDialog
from ui.pages.base import PageBase
from ui.theme import COLORS


class AccountsPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Chart of Accounts",
            subtitle="Create and manage accounts by entity.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins

        self.account_service = AccountService(database)
        self.entity_service = EntityService(database)

        self.search_var = tk.StringVar()
        self.type_var = tk.StringVar(value="All")
        self.status_var = tk.StringVar(value="All")
        self.selected_account_id = None

        self.build()
        self.refresh_accounts()

    def build(self):
        self.header()

        action_bar = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        action_bar.pack(fill="x", padx=28, pady=(0, 16))
        action_bar.grid_columnconfigure(1, weight=1)

        ctk.CTkButton(
            action_bar,
            text="+ New Account",
            command=self.open_new_account_dialog,
            height=36,
        ).grid(row=0, column=0, padx=14, pady=14, sticky="w")

        self.search_entry = ctk.CTkEntry(
            action_bar,
            textvariable=self.search_var,
            placeholder_text="Search accounts...",
            height=36,
        )
        self.search_entry.grid(row=0, column=1, padx=14, pady=14, sticky="ew")
        self.search_entry.bind("<Return>", lambda event: self.refresh_accounts())

        self.type_filter = ctk.CTkOptionMenu(
            action_bar,
            values=["All"] + AccountService.ACCOUNT_TYPES,
            variable=self.type_var,
            command=lambda value: self.refresh_accounts(),
            width=130,
        )
        self.type_filter.grid(row=0, column=2, padx=14, pady=14, sticky="e")

        self.status_filter = ctk.CTkOptionMenu(
            action_bar,
            values=["All"] + AccountService.VALID_STATUSES,
            variable=self.status_var,
            command=lambda value: self.refresh_accounts(),
            width=130,
        )
        self.status_filter.grid(row=0, column=3, padx=14, pady=14, sticky="e")

        ctk.CTkButton(
            action_bar,
            text="Search",
            command=self.refresh_accounts,
            height=36,
            width=90,
        ).grid(row=0, column=4, padx=(0, 14), pady=14, sticky="e")

        table_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        table_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

        self.configure_table_style()

        columns = ("name", "entity", "type", "normal", "balance", "status")
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Account.Treeview",
        )

        self.tree.heading("name", text="Account Name")
        self.tree.heading("entity", text="Entity")
        self.tree.heading("type", text="Type")
        self.tree.heading("normal", text="Normal Balance")
        self.tree.heading("balance", text="Balance")
        self.tree.heading("status", text="Status")

        self.tree.column("name", width=260, anchor="w")
        self.tree.column("entity", width=260, anchor="w")
        self.tree.column("type", width=140, anchor="w")
        self.tree.column("normal", width=140, anchor="w")
        self.tree.column("balance", width=120, anchor="e")
        self.tree.column("status", width=110, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=16)
        scrollbar.pack(side="right", fill="y", padx=(0, 16), pady=16)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self.tree.bind("<Double-1>", lambda event: self.open_edit_account_dialog())

        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=28, pady=(0, 20))

        self.count_label = ctk.CTkLabel(
            footer,
            text="0 accounts",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        )
        self.count_label.pack(side="left")

        ctk.CTkButton(
            footer,
            text="Refresh",
            command=self.refresh_accounts,
            width=90,
        ).pack(side="right", padx=(8, 0))

        ctk.CTkButton(
            footer,
            text="Edit",
            command=self.open_edit_account_dialog,
            width=90,
        ).pack(side="right", padx=(8, 0))

        ctk.CTkButton(
            footer,
            text="Delete",
            command=self.delete_selected_account,
            width=90,
            fg_color="#dc2626",
            hover_color="#991b1b",
        ).pack(side="right", padx=(8, 0))

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Account.Treeview",
            background="#ffffff",
            foreground="#111827",
            rowheight=34,
            fieldbackground="#ffffff",
            borderwidth=0,
            font=("Segoe UI", 10),
        )

        style.configure(
            "Account.Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#f3f4f6",
            foreground="#111827",
        )

        style.map(
            "Account.Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "#ffffff")],
        )

    def refresh_accounts(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        entities = self.entity_service.list_entities()
        entity_lookup = {entity.id: entity.name for entity in entities}

        accounts = self.account_service.list_accounts(
            query=self.search_var.get(),
            account_type=self.type_var.get(),
            status=self.status_var.get(),
        )

        for account in accounts:
            entity_name = entity_lookup.get(account.entity_id, "Unknown Entity")
            balance = f"{float(account.balance or 0):,.2f}"

            self.tree.insert(
                "",
                "end",
                iid=account.id,
                values=(
                    account.name,
                    entity_name,
                    account.account_type,
                    account.normal_balance,
                    balance,
                    account.status,
                ),
            )

        self.count_label.configure(text=f"{len(accounts)} accounts")
        self.selected_account_id = None

    def apply_search(self, query):
        self.search_var.set(query)
        self.refresh_accounts()

    def on_select(self, event=None):
        selected = self.tree.selection()
        self.selected_account_id = selected[0] if selected else None

    def open_new_account_dialog(self):
        entities = self.entity_service.list_entities(status="Active")

        dialog = AccountDialog(
            master=self,
            title="New Account",
            account_service=self.account_service,
            entities=entities,
        )
        self.wait_window(dialog)

        if dialog.saved:
            self.refresh_accounts()

    def open_edit_account_dialog(self):
        if not self.selected_account_id:
            messagebox.showinfo("No account selected", "Select an account first.")
            return

        account = self.account_service.get_account(self.selected_account_id)

        if not account:
            messagebox.showerror("Account not found", "The selected account could not be found.")
            self.refresh_accounts()
            return

        entities = self.entity_service.list_entities(status="Active")

        dialog = AccountDialog(
            master=self,
            title="Edit Account",
            account_service=self.account_service,
            entities=entities,
            account=account,
        )
        self.wait_window(dialog)

        if dialog.saved:
            self.refresh_accounts()

    def delete_selected_account(self):
        if not self.selected_account_id:
            messagebox.showinfo("No account selected", "Select an account first.")
            return

        confirm = messagebox.askyesno(
            "Delete Account",
            "Are you sure you want to delete this account? This cannot be undone.",
        )

        if not confirm:
            return

        deleted = self.account_service.delete_account(self.selected_account_id)

        if deleted:
            self.refresh_accounts()
        else:
            messagebox.showerror("Delete failed", "The selected account could not be deleted.")