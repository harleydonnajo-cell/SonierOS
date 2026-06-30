import customtkinter as ctk
from tkinter import messagebox

from services.entity_service import EntityService
from ui.theme import COLORS


class EntityDialog(ctk.CTkToplevel):
    def __init__(self, master, title, entity_service, entity=None):
        super().__init__(master)

        self.entity_service = entity_service
        self.entity = entity
        self.saved = False

        self.title(title)
        self.geometry("560x700")
        self.minsize(560, 700)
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

        self.name_entry = self.add_entry("Name", 0)

        self.type_menu = self.add_option(
            "Entity Type",
            2,
            EntityService.VALID_ENTITY_TYPES,
            "Individual",
        )

        self.tax_id_entry = self.add_entry("EIN / Tax ID", 4)

        self.status_menu = self.add_option(
            "Status",
            6,
            EntityService.VALID_STATUSES,
            "Active",
        )

        ctk.CTkLabel(
            self.form,
            text="Notes",
            font=("Segoe UI", 12, "bold"),
        ).grid(row=8, column=0, padx=18, pady=(14, 4), sticky="w")

        self.notes_text = ctk.CTkTextbox(self.form, height=130)
        self.notes_text.grid(row=9, column=0, padx=18, pady=(0, 18), sticky="nsew")

        self.form.grid_rowconfigure(9, weight=1)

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
            command=self.save_entity,
            width=120,
            height=38,
        ).grid(row=0, column=2, padx=(8, 0), sticky="e")

        if self.entity:
            self.load_entity()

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

    def load_entity(self):
        self.name_entry.insert(0, self.entity.name or "")
        self.type_menu.set(self.entity.entity_type or "Individual")
        self.tax_id_entry.insert(0, self.entity.tax_id or "")
        self.status_menu.set(self.entity.status or "Active")
        self.notes_text.insert("1.0", self.entity.notes or "")

    def save_entity(self):
        name = self.name_entry.get()
        entity_type = self.type_menu.get()
        tax_id = self.tax_id_entry.get()
        status = self.status_menu.get()
        notes = self.notes_text.get("1.0", "end").strip()

        try:
            if self.entity:
                saved_entity = self.entity_service.update_entity(
                    entity_id=self.entity.id,
                    name=name,
                    entity_type=entity_type,
                    tax_id=tax_id,
                    status=status,
                    notes=notes,
                )

                if not saved_entity:
                    messagebox.showerror("Save Failed", "The entity could not be updated.")
                    return
            else:
                self.entity_service.create_entity(
                    name=name,
                    entity_type=entity_type,
                    tax_id=tax_id,
                    status=status,
                    notes=notes,
                )

            self.saved = True
            self.destroy()

        except ValueError as error:
            messagebox.showerror("Validation Error", str(error))
        except Exception as error:
            messagebox.showerror("Save Failed", str(error))