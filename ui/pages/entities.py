import tkinter as tk
from tkinter import ttk, messagebox

import customtkinter as ctk

from services.entity_service import EntityService
from ui.dialogs.entity_dialog import EntityDialog
from ui.pages.base import PageBase
from ui.theme import COLORS


class EntitiesPage(PageBase):
    def __init__(self, master, app_state, settings, database, plugins):
        super().__init__(
            master,
            title="Entities",
            subtitle="Create and manage people, trusts, estates, companies, ministries, and organizations.",
        )

        self.app_state = app_state
        self.settings = settings
        self.database = database
        self.plugins = plugins
        self.entity_service = EntityService(database)

        self.search_var = tk.StringVar()
        self.status_var = tk.StringVar(value="All")
        self.selected_entity_id = None

        self.build()
        self.refresh_entities()

    def build(self):
        self.header()

        action_bar = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        action_bar.pack(fill="x", padx=28, pady=(0, 16))
        action_bar.grid_columnconfigure(1, weight=1)

        ctk.CTkButton(
            action_bar,
            text="+ New Entity",
            command=self.open_new_entity_dialog,
            height=36,
        ).grid(row=0, column=0, padx=14, pady=14, sticky="w")

        self.search_entry = ctk.CTkEntry(
            action_bar,
            textvariable=self.search_var,
            placeholder_text="Search entities...",
            height=36,
        )
        self.search_entry.grid(row=0, column=1, padx=14, pady=14, sticky="ew")
        self.search_entry.bind("<Return>", lambda event: self.refresh_entities())

        self.status_filter = ctk.CTkOptionMenu(
            action_bar,
            values=["All", "Active", "Inactive", "Archived"],
            variable=self.status_var,
            command=lambda value: self.refresh_entities(),
            width=130,
        )
        self.status_filter.grid(row=0, column=2, padx=14, pady=14, sticky="e")

        ctk.CTkButton(
            action_bar,
            text="Search",
            command=self.refresh_entities,
            height=36,
            width=90,
        ).grid(row=0, column=3, padx=(0, 14), pady=14, sticky="e")

        table_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=14)
        table_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

        self.configure_table_style()

        columns = ("name", "type", "tax_id", "status", "created")
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Entity.Treeview",
        )

        self.tree.heading("name", text="Name")
        self.tree.heading("type", text="Type")
        self.tree.heading("tax_id", text="EIN / Tax ID")
        self.tree.heading("status", text="Status")
        self.tree.heading("created", text="Created")

        self.tree.column("name", width=340, anchor="w")
        self.tree.column("type", width=160, anchor="w")
        self.tree.column("tax_id", width=160, anchor="w")
        self.tree.column("status", width=110, anchor="w")
        self.tree.column("created", width=150, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=16)
        scrollbar.pack(side="right", fill="y", padx=(0, 16), pady=16)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self.tree.bind("<Double-1>", lambda event: self.open_edit_entity_dialog())

        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=28, pady=(0, 20))

        self.count_label = ctk.CTkLabel(
            footer,
            text="0 entities",
            font=("Segoe UI", 12),
            text_color=COLORS["muted"],
        )
        self.count_label.pack(side="left")

        ctk.CTkButton(
            footer,
            text="Refresh",
            command=self.refresh_entities,
            width=90,
        ).pack(side="right", padx=(8, 0))

        ctk.CTkButton(
            footer,
            text="Edit",
            command=self.open_edit_entity_dialog,
            width=90,
        ).pack(side="right", padx=(8, 0))

        ctk.CTkButton(
            footer,
            text="Delete",
            command=self.delete_selected_entity,
            width=90,
            fg_color="#dc2626",
            hover_color="#991b1b",
        ).pack(side="right", padx=(8, 0))

    def configure_table_style(self):
        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Entity.Treeview",
            background="#ffffff",
            foreground="#111827",
            rowheight=34,
            fieldbackground="#ffffff",
            borderwidth=0,
            font=("Segoe UI", 10),
        )

        style.configure(
            "Entity.Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#f3f4f6",
            foreground="#111827",
        )

        style.map(
            "Entity.Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "#ffffff")],
        )

    def refresh_entities(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        entities = self.entity_service.list_entities(
            query=self.search_var.get(),
            status=self.status_var.get(),
        )

        for entity in entities:
            created = entity.created_at.strftime("%Y-%m-%d") if entity.created_at else ""
            self.tree.insert(
                "",
                "end",
                iid=entity.id,
                values=(
                    entity.name,
                    entity.entity_type,
                    entity.tax_id or "",
                    entity.status,
                    created,
                ),
            )

        self.count_label.configure(text=f"{len(entities)} entities")
        self.selected_entity_id = None

    def apply_search(self, query):
        self.search_var.set(query)
        self.refresh_entities()

    def on_select(self, event=None):
        selected = self.tree.selection()
        self.selected_entity_id = selected[0] if selected else None

    def open_new_entity_dialog(self):
        dialog = EntityDialog(
            master=self,
            title="New Entity",
            entity_service=self.entity_service,
        )
        self.wait_window(dialog)

        if dialog.saved:
            self.refresh_entities()

    def open_edit_entity_dialog(self):
        if not self.selected_entity_id:
            messagebox.showinfo("No entity selected", "Select an entity first.")
            return

        entity = self.entity_service.get_entity(self.selected_entity_id)

        if not entity:
            messagebox.showerror("Entity not found", "The selected entity could not be found.")
            self.refresh_entities()
            return

        dialog = EntityDialog(
            master=self,
            title="Edit Entity",
            entity_service=self.entity_service,
            entity=entity,
        )
        self.wait_window(dialog)

        if dialog.saved:
            self.refresh_entities()

    def delete_selected_entity(self):
        if not self.selected_entity_id:
            messagebox.showinfo("No entity selected", "Select an entity first.")
            return

        confirm = messagebox.askyesno(
            "Delete Entity",
            "Are you sure you want to delete this entity? This cannot be undone.",
        )

        if not confirm:
            return

        deleted = self.entity_service.delete_entity(self.selected_entity_id)

        if deleted:
            self.refresh_entities()
        else:
            messagebox.showerror("Delete failed", "The selected entity could not be deleted.")