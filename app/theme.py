import customtkinter as ctk


class Theme:
    BACKGROUND = "#0B1220"
    SIDEBAR = "#101A2C"
    CARD = "#15233B"
    CARD_HOVER = "#1B2E4D"
    PRIMARY = "#2563EB"
    PRIMARY_HOVER = "#1D4ED8"
    TEXT = "#F8FAFC"
    MUTED = "#A7B3C7"
    BORDER = "#263955"
    SUCCESS = "#22C55E"
    WARNING = "#F59E0B"

    @classmethod
    def apply(cls, root: ctk.CTk) -> None:
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        root.configure(fg_color=cls.BACKGROUND)
