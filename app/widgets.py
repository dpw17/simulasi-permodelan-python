import customtkinter as ctk

from app.theme import Theme


class SectionTitle(ctk.CTkFrame):
    def __init__(self, master, title: str, subtitle: str = "") -> None:
        super().__init__(
            master,
            fg_color="transparent",
            corner_radius=0,
        )
        ctk.CTkLabel(
            self,
            text=title,
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=Theme.TEXT,
            anchor="w",
        ).pack(fill="x")
        if subtitle:
            ctk.CTkLabel(
                self,
                text=subtitle,
                font=ctk.CTkFont(size=14),
                text_color=Theme.MUTED,
                anchor="w",
            ).pack(fill="x", pady=(6, 0))


class IdentityCard(ctk.CTkFrame):
    def __init__(self, master) -> None:
        super().__init__(
            master,
            fg_color=Theme.CARD,
            corner_radius=16,
            border_width=1,
            border_color=Theme.BORDER,
        )
        ctk.CTkLabel(
            self,
            text="IDENTITAS MAHASISWA",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=Theme.PRIMARY,
            anchor="w",
        ).pack(fill="x", padx=20, pady=(16, 10))

        identities = [
            ("NIM", "[ISI NIM]"),
            ("Nama Lengkap", "[ISI NAMA LENGKAP]"),
            ("Mata Kuliah", "Simulasi Permodelan"),
            ("Kelas", "R.02"),
            ("Program Studi", "Informatika"),
        ]
        for label, value in identities:
            row = ctk.CTkFrame(self, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=3)
            ctk.CTkLabel(
                row,
                text=f"{label}:",
                width=130,
                font=ctk.CTkFont(size=13),
                text_color=Theme.MUTED,
                anchor="w",
            ).pack(side="left")
            ctk.CTkLabel(
                row,
                text=value,
                font=ctk.CTkFont(size=13, weight="bold"),
                text_color=Theme.TEXT,
                anchor="w",
            ).pack(side="left", fill="x", expand=True)


class MateriCard(ctk.CTkFrame):
    def __init__(self, master, number: int, title: str, on_open) -> None:
        super().__init__(
            master,
            fg_color=Theme.CARD,
            corner_radius=14,
            border_width=1,
            border_color=Theme.BORDER,
        )
        self.grid_propagate(False)

        ctk.CTkLabel(
            self,
            text=f"{number:02d}",
            width=42,
            height=42,
            corner_radius=10,
            fg_color=Theme.PRIMARY,
            text_color=Theme.TEXT,
            font=ctk.CTkFont(size=14, weight="bold"),
        ).grid(row=0, column=0, rowspan=2, padx=(16, 12), pady=16)

        ctk.CTkLabel(
            self,
            text=title,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=Theme.TEXT,
            wraplength=260,
            justify="left",
            anchor="w",
        ).grid(row=0, column=1, sticky="sw", padx=(0, 12), pady=(15, 2))

        ctk.CTkButton(
            self,
            text="Buka Modul",
            width=110,
            height=32,
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            command=lambda: on_open(number),
        ).grid(row=1, column=1, sticky="nw", padx=(0, 12), pady=(2, 14))
        self.grid_columnconfigure(1, weight=1)
