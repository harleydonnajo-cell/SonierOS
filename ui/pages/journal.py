import tkinter as tk
from tkinter import ttk, messagebox

import customtkinter as ctk

from services.entity_service import EntityService
from services.journal_service import JournalService
from ui.dialogs.journal_dialog import JournalDialog
from ui.pages.base import PageBase
from ui.theme import COLORS


class JournalPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Journal Entries",
            subtitle="Create, review, and post balanced debit/credit journal entries.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins

        self.journal_service = JournalService(database)
        self.entity_service = EntityService(database)

        self.search_var = tk.StringVar()
        self.status_var = tk.StringVar(value="All")
        self.selected_entry_id = None

        self.build()
        self.refresh_entries()

    def build(self):
        self.header()

        action_bar = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        action_bar.pack(fill="x", padx=28, pady=(0, 16))
        action_bar.grid_columnconfigure(1, weight=1)

        ctk.CTkButton(
            action_bar,
            text="+ New Journal Entry",
            command=self.open_new_dialog,
            height=36,
        ).grid(row=0, column=0, padx=14, pady=14, sticky="w")

        self.search_entry = ctk.CTkEntry(
            action_bar,
            textvariable=self.search_var,
            placeholder_text="Search journal entries...",
            height=36,
        )
        self.search_entry.grid(row=0, column=1, padx=14, pady=14, sticky="ew")
        self.search_entry.bind("<Return>", lambda event: self.refresh_entries())

        self.status_filter = ctk.CTkOptionMenu(
            action_bar,
            values=["All"] + JournalService.VALID_STATUSES,
            variable=self.status_var,
            command=lambda value: self.refresh_entries(),
            width=130,
        )
        self.status_filter.grid(row=0, column=2, padx=14, pady=14, sticky="e")

        ctk.CTkButton(
            action_bar,
            text="Search",
            command=self.refresh_entries,
            height=36,
            width=90,
        ).grid(row=0, column=3, padx=(0, 14), pady=14, sticky="e")

        table_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        table_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

        self.configure_table_style()

        columns = ("date", "entity", "reference", "memo", "debits", "credits", "status")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", style="Journal.Treeview")

        self.tree.heading("date", text="Date")
        self.tree.heading("entity", text="Entity")
        self.tree.heading("reference", text="Reference")
        self.tree.heading("memo", text="Memo")
        self.tree.heading("debits", text="Debits")
        self.tree.heading("credits", text="Credits")
        self.tree.heading("status", text="Status")

        self.tree.column("date", width=110, anchor="w")
        self.tree.column("entity", width=220, anchor="w")
        self.tree.column("reference", width=130, anchor="w")
        self.tree.column("memo", width=280, anchor="w")
        self.tree.column("debits", width=120, anchor="e")
        self.tree.column("credits", width=120, anchor="e")
        self.tree.column("status", width=100, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=16)
        scrollbar.pack(side="right", fill="y", padx=(0, 16), pady=16)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self.tree.bind("<Double-1>", lambda event: self.open_edit_dialog())

        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=28, pady=(0, 20))

        self.count_label = ctk.CTkLabel(
            footer,
            text="0 journal entries",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        )
        self.count_label.pack(side="left")

        ctk.CTkButton(footer, text="Post", command=self.post_selected_entry, width=90).pack(side="right", padx=(8, 0))
        ctk.CTkButton(footer, text="Edit", command=self.open_edit_dialog, width=90).pack(side="right", padx=(8, 0))
        ctk.CTkButton(
            footer,
            text="Delete",
            command=self.delete_selected_entry,
            width=90,
            fg_color="#dc2626",
            hover_color="#991b1b",
        ).pack(side="right", padx=(8, 0))
        ctk.CTkButton(footer, text="Refresh", command=self.refresh_entries, width=90).pack(side="right", padx=(8, 0))

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Journal.Treeview",
            background="#ffffff",
            foreground="#111827",
            rowheight=34,
            fieldbackground="#ffffff",
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Journal.Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#f3f4f6",
            foreground="#111827",
        )
        style.map(
            "Journal.Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "#ffffff")],
        )

    def refresh_entries(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        entities = self.entity_service.list_entities()
        entity_lookup = {entity.id: entity.name for entity in entities}

        entries = self.journal_service.list_journal_entries(
            query=self.search_var.get(),
            status=self.status_var.get(),
        )

        for entry in entries:
            entity_name = entity_lookup.get(entry.entity_id, "Unknown Entity")
            total_debits = f"{entry.total_debits():,.2f}"
            total_credits = f"{entry.total_credits():,.2f}"

            self.tree.insert(
                "",
                "end",
                iid=entry.id,
                values=(
                    entry.entry_date.strftime("%Y-%m-%d"),
                    entity_name,
                    entry.reference or "",
                    entry.memo or "",
                    total_debits,
                    total_credits,
                    entry.status,
                ),
            )

        self.count_label.configure(text=f"{len(entries)} journal entries")
        self.selected_entry_id = None

    def apply_search(self, query):
        self.search_var.set(query)
        self.refresh_entries()

    def on_select(self, event=None):
        selected = self.tree.selection()
        self.selected_entry_id = selected[0] if selected else None

    def open_new_dialog(self):
        dialog = JournalDialog(
            master=self,
            title="New Journal Entry",
            database=self.database,
        )
        self.wait_window(dialog)

        if dialog.saved:
            self.refresh_entries()

    def open_edit_dialog(self):
        if not self.selected_entry_id:
            messagebox.showinfo("No entry selected", "Select a journal entry first.")
            return

        entry = self.journal_service.get_journal_entry(self.selected_entry_id)

        if not entry:
            messagebox.showerror("Entry not found", "The selected journal entry could not be found.")
            self.refresh_entries()
            return

        if entry.status == "Posted":
            messagebox.showinfo("Posted Entry", "Posted journal entries cannot be edited.")
            return

        dialog = JournalDialog(
            master=self,
            title="Edit Journal Entry",
            database=self.database,
            journal_entry=entry,
        )
        self.wait_window(dialog)

        if dialog.saved:
            self.refresh_entries()

    def post_selected_entry(self):
        if not self.selected_entry_id:
            messagebox.showinfo("No entry selected", "Select a journal entry first.")
            return

        confirm = messagebox.askyesno("Post Journal Entry", "Post this entry and update account balances?")

        if not confirm:
            return

        try:
            self.journal_service.post_journal_entry(self.selected_entry_id)
            self.refresh_entries()
        except Exception as error:
            messagebox.showerror("Post Failed", str(error))

    def delete_selected_entry(self):
        if not self.selected_entry_id:
            messagebox.showinfo("No entry selected", "Select a journal entry first.")
            return

        entry = self.journal_service.get_journal_entry(self.selected_entry_id)

        if entry and entry.status == "Posted":
            messagebox.showinfo("Posted Entry", "Posted journal entries cannot be deleted.")
            return

        confirm = messagebox.askyesno("Delete Journal Entry", "Delete this journal entry?")

        if not confirm:
            return

        deleted = self.journal_service.delete_journal_entry(self.selected_entry_id)

        if deleted:
            self.refresh_entries()
        else:
            messagebox.showerror("Delete failed", "The selected journal entry could not be deleted.")
