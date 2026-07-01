import customtkinter as ctk
from tkinter import messagebox

from services.account_service import AccountService
from ui.theme import COLORS


class AccountDialog(ctk.CTkToplevel):
    def __init__(self, master, title, account_service, entities, account=None):
        super().__init__(master)

        self.account_service = account_service
        self.entities = entities
        self.account = account
        self.saved = False

        self.entity_lookup = {entity.name: entity.id for entity in entities}

        self.title(title)
        self.geometry("560x620")
        self.minsize(560, 620)
        self.resizable(True, True)
        self.grab_set()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 24, "bold"),
        ).grid(row=0, column=0, padx=24, pady=(24, 8), sticky="w")

        self.form = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        self.form.grid(row=1, column=0, padx=24, pady=16, sticky="nsew")
        self.form.grid_columnconfigure(0, weight=1)

        self.entity_menu = self.add_option(
            "Entity",
            0,
            list(self.entity_lookup.keys()) or ["No entities available"],
            list(self.entity_lookup.keys())[0] if self.entity_lookup else "No entities available",
        )

        self.name_entry = self.add_entry("Account Name", 2)

        self.account_type_menu = self.add_option(
            "Account Type",
            4,
            AccountService.ACCOUNT_TYPES,
            "Asset",
        )

        self.normal_balance_menu = self.add_option(
            "Normal Balance",
            6,
            AccountService.NORMAL_BALANCES,
            "Debit",
        )

        self.balance_entry = self.add_entry("Opening Balance", 8)

        self.status_menu = self.add_option(
            "Status",
            10,
            AccountService.VALID_STATUSES,
            "Active",
        )

        button_row = ctk.CTkFrame(self, fg_color="transparent")
        button_row.grid(row=2, column=0, padx=24, pady=(0, 24), sticky="ew")
        button_row.grid_columnconfigure(0, weight=1)

        ctk.CTkButton(
            button_row,
            text="Cancel",
            command=self.destroy,
            fg_color="#6b7280",
            hover_color="#4b5563",
            width=120,
            height=38,
        ).grid(row=0, column=1, padx=(8, 0), sticky="e")

        ctk.CTkButton(
            button_row,
            text="Save",
            command=self.save_account,
            width=120,
            height=38,
        ).grid(row=0, column=2, padx=(8, 0), sticky="e")

        if self.account:
            self.load_account()
        else:
            self.balance_entry.insert(0, "0.00")

        self.name_entry.focus_set()

    def add_entry(self, label, row):
        ctk.CTkLabel(
            self.form,
            text=label,
            font=("Segoe UI", 12, "bold"),
        ).grid(row=row, column=0, padx=18, pady=(14, 4), sticky="w")

        entry = ctk.CTkEntry(self.form, height=36)
        entry.grid(row=row + 1, column=0, padx=18, pady=(0, 4), sticky="ew")
        return entry

    def add_option(self, label, row, values, default):
        ctk.CTkLabel(
            self.form,
            text=label,
            font=("Segoe UI", 12, "bold"),
        ).grid(row=row, column=0, padx=18, pady=(14, 4), sticky="w")

        menu = ctk.CTkOptionMenu(self.form, values=values, height=36)
        menu.set(default)
        menu.grid(row=row + 1, column=0, padx=18, pady=(0, 4), sticky="ew")
        return menu

    def load_account(self):
        selected_entity_name = None

        for entity_name, entity_id in self.entity_lookup.items():
            if entity_id == self.account.entity_id:
                selected_entity_name = entity_name
                break

        if selected_entity_name:
            self.entity_menu.set(selected_entity_name)

        self.name_entry.insert(0, self.account.name or "")
        self.account_type_menu.set(self.account.account_type or "Asset")
        self.normal_balance_menu.set(self.account.normal_balance or "Debit")
        self.balance_entry.insert(0, str(self.account.balance or "0.00"))
        self.status_menu.set(self.account.status or "Active")

    def save_account(self):
        entity_name = self.entity_menu.get()

        if entity_name not in self.entity_lookup:
            messagebox.showerror("Entity Required", "Create an entity before creating accounts.")
            return

        entity_id = self.entity_lookup[entity_name]
        name = self.name_entry.get()
        account_type = self.account_type_menu.get()
        normal_balance = self.normal_balance_menu.get()
        status = self.status_menu.get()

        try:
            balance = float(self.balance_entry.get() or 0)
        except ValueError:
            messagebox.showerror("Invalid Balance", "Opening balance must be a number.")
            return

        try:
            if self.account:
                saved_account = self.account_service.update_account(
                    account_id=self.account.id,
                    entity_id=entity_id,
                    name=name,
                    account_type=account_type,
                    normal_balance=normal_balance,
                    balance=balance,
                    status=status,
                )

                if not saved_account:
                    messagebox.showerror("Save Failed", "The account could not be updated.")
                    return
            else:
                self.account_service.create_account(
                    entity_id=entity_id,
                    name=name,
                    account_type=account_type,
                    normal_balance=normal_balance,
                    balance=balance,
                    status=status,
                )

            self.saved = True
            self.destroy()

        except ValueError as error:
            messagebox.showerror("Validation Error", str(error))
        except Exception as error:
            messagebox.showerror("Save Failed", str(error))