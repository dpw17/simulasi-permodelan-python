import customtkinter as ctk

from app.navigation import MATERI_TITLES
from app.theme import Theme
from app.widgets import IdentityCard, MateriCard, SectionTitle


class Dashboard(ctk.CTkScrollableFrame):
    def __init__(self, master, on_open_materi) -> None:
        super().__init__(
            master,
            fg_color=Theme.BACKGROUND,
            corner_radius=0,
            scrollbar_button_color=Theme.BORDER,
        )
        self.grid_columnconfigure(0, weight=1)

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=30, pady=(24, 18))
        header.grid_columnconfigure(0, weight=1)

        SectionTitle(
            header,
            "SIMULASI PERMODELAN",
            "Python Simulation Learning Application",
        ).grid(row=0, column=0, sticky="w")

        identity = IdentityCard(header)
        identity.grid(row=0, column=1, sticky="e", padx=(20, 0))

        ctk.CTkLabel(
            self,
            text="Materi Pembelajaran",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=Theme.TEXT,
            anchor="w",
        ).grid(row=1, column=0, sticky="w", padx=30, pady=(8, 12))

        cards = ctk.CTkFrame(self, fg_color="transparent")
        cards.grid(row=2, column=0, sticky="nsew", padx=30, pady=(0, 30))
        cards.grid_columnconfigure((0, 1), weight=1, uniform="cards")

        for index, title in enumerate(MATERI_TITLES, start=1):
            card = MateriCard(cards, index, title, on_open_materi)
            card.grid(
                row=(index - 1) // 2,
                column=(index - 1) % 2,
                sticky="ew",
                padx=8,
                pady=8,
                ipady=2,
            )
