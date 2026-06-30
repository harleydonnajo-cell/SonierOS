import customtkinter as ctk
from ui.theme import COLORS


class Toolbar(ctk.CTkFrame):
    def __init__(self, master, on_search, on_theme_change):
        super().__init__(master, height=64, fg_color=COLORS["toolbar"], corner_radius=14)

        self.on_search = on_search
        self.on_theme_change = on_theme_change

        self.grid_columnconfigure(1, weight=1)

        self.title_label = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=("Segoe UI", 22, "bold"),
            text_color=COLORS["text"],
        )
        self.title_label.grid(row=0, column=0, padx=18, pady=14, sticky="w")

        self.search_entry = ctk.CTkEntry(
            self,
            placeholder_text="Search current page...",
            height=36,
            width=360,
        )
        self.search_entry.grid(row=0, column=1, padx=18, pady=14, sticky="e")
        self.search_entry.bind("<Return>", self._search)

        self.theme_menu = ctk.CTkOptionMenu(
            self,
            values=["Light", "Dark", "System"],
            command=self.on_theme_change,
            width=120,
        )
        self.theme_menu.grid(row=0, column=2, padx=(0, 18), pady=14, sticky="e")

    def _search(self, event=None):
        self.on_search(self.search_entry.get())

    def set_title(self, title):
        self.title_label.configure(text=title)

    def clear_search(self):
        self.search_entry.delete(0, "end")