import customtkinter as ctk


LIGHT_COLORS = {
    "sidebar": "#111820",
    "sidebar_hover": "#24313d",
    "content": "#f4f6f8",
    "surface": "#ffffff",
    "card": "#ffffff",
    "toolbar": "#ffffff",
    "statusbar": "#ffffff",
    "text": "#111827",
    "muted": "#6b7280",
    "border": "#d1d5db",
    "accent": "#2563eb",
}


DARK_COLORS = {
    "sidebar": "#0b1117",
    "sidebar_hover": "#1f2937",
    "content": "#111827",
    "surface": "#1f2937",
    "card": "#1f2937",
    "toolbar": "#1f2937",
    "statusbar": "#1f2937",
    "text": "#f9fafb",
    "muted": "#9ca3af",
    "border": "#374151",
    "accent": "#3b82f6",
}


COLORS = LIGHT_COLORS.copy()


def apply_theme(theme="Light"):
    normalized = theme if theme in ["Light", "Dark", "System"] else "Light"
    ctk.set_appearance_mode(normalized)
    ctk.set_default_color_theme("blue")

    COLORS.clear()

    if normalized == "Dark":
        COLORS.update(DARK_COLORS)
    else:
        COLORS.update(LIGHT_COLORS)
