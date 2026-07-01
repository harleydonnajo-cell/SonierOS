from datetime import date
from tkinter import messagebox

import customtkinter as ctk

from services.account_service import AccountService
from services.entity_service import EntityService
from services.journal_service import JournalService
from ui.theme import COLORS


class JournalDialog(ctk.CTkToplevel):
    def __init__(self, master, title, database, journal_entry=None):
        super().__init__(master)

        self.database = database
        self.journal_entry = journal_entry
        self.saved = False

        self.entity_service = EntityService(database)
        self.account_service = AccountService(database)
        self.journal_service = JournalService(database)

        self.entities = self.entity_service.list_entities(status="Active")
        self.accounts = self.account_service.list_accounts(status="Active")

        self.entity_lookup = {entity.name: entity.id for entity in self.entities}
        self.account_lookup = {account.name: account.id for account in self.accounts}

        self.title(title)
        self.geometry("760x720")
        self.minsize(760, 720)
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
        self.form.grid_columnconfigure(1, weight=1)

        self.entity_menu = self.add_option(
            "Entity",
            0,
            0,
            list(self.entity_lookup.keys()) or ["No entities available"],
            list(self.entity_lookup.keys())[0] if self.entity_lookup else "No entities available",
        )

        self.date_entry = self.add_entry("Entry Date YYYY-MM-DD", 0, 1)
        self.date_entry.insert(0, date.today().strftime("%Y-%m-%d"))

        self.reference_entry = self.add_entry("Reference", 2, 0)
        self.memo_entry = self.add_entry("Memo", 2, 1)

        ctk.CTkLabel(
            self.form,
            text="Line 1",
            font=("Segoe UI", 13, "bold"),
        ).grid(row=4, column=0, padx=18, pady=(18, 4), sticky="w")

        ctk.CTkLabel(
            self.form,
            text="Line 2",
            font=("Segoe UI", 13, "bold"),
        ).grid(row=4, column=1, padx=18, pady=(18, 4), sticky="w")

        self.line1_account = self.add_option(
            "Account",
            5,
            0,
            list(self.account_lookup.keys()) or ["No accounts available"],
            list(self.account_lookup.keys())[0] if self.account_lookup else "No accounts available",
        )
        self.line2_account = self.add_option(
            "Account",
            5,
            1,
            list(self.account_lookup.keys()) or ["No accounts available"],
            list(self.account_lookup.keys())[0] if self.account_lookup else "No accounts available",
        )

        self.line1_debit = self.add_entry("Debit", 7, 0)
        self.line1_credit = self.add_entry("Credit", 9, 0)
        self.line2_debit = self.add_entry("Debit", 7, 1)
        self.line2_credit = self.add_entry("Credit", 9, 1)

        self.line1_memo = self.add_entry("Line Memo", 11, 0)
        self.line2_memo = self.add_entry("Line Memo", 11, 1)

        self.line1_debit.insert(0, "0.00")
        self.line1_credit.insert(0, "0.00")
        self.line2_debit.insert(0, "0.00")
        self.line2_credit.insert(0, "0.00")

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
            text="Save Draft",
            command=self.save_entry,
            width=120,
            height=38,
        ).grid(row=0, column=2, padx=(8, 0), sticky="e")

        if self.journal_entry:
            self.load_entry()

    def add_entry(self, label, row, column):
        ctk.CTkLabel(
            self.form,
            text=label,
            font=("Segoe UI", 12, "bold"),
        ).grid(row=row, column=column, padx=18, pady=(14, 4), sticky="w")

        entry = ctk.CTkEntry(self.form, height=36)
        entry.grid(row=row + 1, column=column, padx=18, pady=(0, 4), sticky="ew")
        return entry

    def add_option(self, label, row, column, values, default):
        ctk.CTkLabel(
            self.form,
            text=label,
            font=("Segoe UI", 12, "bold"),
        ).grid(row=row, column=column, padx=18, pady=(14, 4), sticky="w")

        menu = ctk.CTkOptionMenu(self.form, values=values, height=36)
        menu.set(default)
        menu.grid(row=row + 1, column=column, padx=18, pady=(0, 4), sticky="ew")
        return menu

    def load_entry(self):
        entity_name = self._find_entity_name(self.journal_entry.entity_id)
        if entity_name:
            self.entity_menu.set(entity_name)

        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, self.journal_entry.entry_date.strftime("%Y-%m-%d"))
        self.reference_entry.insert(0, self.journal_entry.reference or "")
        self.memo_entry.insert(0, self.journal_entry.memo or "")

        lines = list(self.journal_entry.lines)

        if len(lines) >= 1:
            self._load_line(lines[0], 1)

        if len(lines) >= 2:
            self._load_line(lines[1], 2)

    def _load_line(self, line, line_number):
        account_name = self._find_account_name(line.account_id)

        if line_number == 1:
            if account_name:
                self.line1_account.set(account_name)
            self.line1_debit.delete(0, "end")
            self.line1_debit.insert(0, str(line.debit or "0.00"))
            self.line1_credit.delete(0, "end")
            self.line1_credit.insert(0, str(line.credit or "0.00"))
            self.line1_memo.insert(0, line.memo or "")
        else:
            if account_name:
                self.line2_account.set(account_name)
            self.line2_debit.delete(0, "end")
            self.line2_debit.insert(0, str(line.debit or "0.00"))
            self.line2_credit.delete(0, "end")
            self.line2_credit.insert(0, str(line.credit or "0.00"))
            self.line2_memo.insert(0, line.memo or "")

    def save_entry(self):
        entity_name = self.entity_menu.get()

        if entity_name not in self.entity_lookup:
            messagebox.showerror("Entity Required", "Create an entity before creating journal entries.")
            return

        if self.line1_account.get() not in self.account_lookup or self.line2_account.get() not in self.account_lookup:
            messagebox.showerror("Accounts Required", "Create accounts before creating journal entries.")
            return

        try:
            lines = [
                {
                    "account_id": self.account_lookup[self.line1_account.get()],
                    "debit": float(self.line1_debit.get() or 0),
                    "credit": float(self.line1_credit.get() or 0),
                    "memo": self.line1_memo.get(),
                },
                {
                    "account_id": self.account_lookup[self.line2_account.get()],
                    "debit": float(self.line2_debit.get() or 0),
                    "credit": float(self.line2_credit.get() or 0),
                    "memo": self.line2_memo.get(),
                },
            ]

            if self.journal_entry:
                saved_entry = self.journal_service.update_journal_entry(
                    journal_entry_id=self.journal_entry.id,
                    entity_id=self.entity_lookup[entity_name],
                    entry_date=self.date_entry.get(),
                    memo=self.memo_entry.get(),
                    reference=self.reference_entry.get(),
                    status="Draft",
                    lines=lines,
                )

                if not saved_entry:
                    messagebox.showerror("Save Failed", "The journal entry could not be updated.")
                    return
            else:
                self.journal_service.create_journal_entry(
                    entity_id=self.entity_lookup[entity_name],
                    entry_date=self.date_entry.get(),
                    memo=self.memo_entry.get(),
                    reference=self.reference_entry.get(),
                    status="Draft",
                    lines=lines,
                )

            self.saved = True
            self.destroy()

        except ValueError as error:
            messagebox.showerror("Validation Error", str(error))
        except Exception as error:
            messagebox.showerror("Save Failed", str(error))

    def _find_entity_name(self, entity_id):
        for name, current_id in self.entity_lookup.items():
            if current_id == entity_id:
                return name
        return None

    def _find_account_name(self, account_id):
        for name, current_id in self.account_lookup.items():
            if current_id == account_id:
                return name
        return None
