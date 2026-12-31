import customtkinter as ctk

from app.theme import Theme
from app.materi_page import MateriPage
from modules import (
    materi_01,
    materi_02,
    materi_03,
    materi_04,
    materi_05,
    materi_06,
    materi_07,
    materi_08,
    materi_09,
    materi_10,
)


MATERI_TITLES = [
    "Konsep Dasar Simulasi",
    "Konsep Sistem dan Identifikasi Masalah",
    "Pemodelan Sistem",
    "Klasifikasi dan Metode Simulasi",
    "Probabilitas dan Distribusi",
    "Bilangan Acak dan RNG",
    "Simulasi Monte Carlo",
    "Discrete Event Simulation",
    "Pemodelan Sistem Antrean",
    "Implementasi Model Simulasi",
]


class NavigationController(ctk.CTkFrame):
    def __init__(self, master, on_exit) -> None:
        super().__init__(
            master,
            width=245,
            corner_radius=0,
            fg_color=Theme.SIDEBAR,
        )
        self.on_exit = on_exit
        self.buttons = {}
        self.active_placeholder = None

        ctk.CTkLabel(
            self,
            text="SIMULASI\nPERMODELAN",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color=Theme.TEXT,
            justify="left",
        ).pack(anchor="w", padx=22, pady=(24, 18))

        self.dashboard_button = ctk.CTkButton(
            self,
            text="Dashboard",
            height=38,
            anchor="w",
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            command=self.show_dashboard,
        )
        self.dashboard_button.pack(fill="x", padx=14, pady=(0, 10))

        nav_scroll = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=Theme.BORDER,
        )
        nav_scroll.pack(fill="both", expand=True, padx=8)

        for number, title in enumerate(MATERI_TITLES, start=1):
            button = ctk.CTkButton(
                nav_scroll,
                text=f"{number:02d}  {title}",
                height=36,
                anchor="w",
                fg_color="transparent",
                hover_color=Theme.CARD,
                text_color=Theme.MUTED,
                command=lambda n=number: self.request_materi(n),
            )
            button.pack(fill="x", pady=2)
            self.buttons[number] = button

        ctk.CTkButton(
            self,
            text="Tentang Aplikasi",
            height=38,
            fg_color=Theme.CARD,
            hover_color=Theme.CARD_HOVER,
            command=self.show_about,
        ).pack(fill="x", padx=14, pady=(10, 6))
        ctk.CTkButton(
            self,
            text="Keluar",
            height=38,
            fg_color="#7F1D1D",
            hover_color="#991B1B",
            command=self.on_exit,
        ).pack(fill="x", padx=14, pady=(0, 18))

    def set_active(self, number: int | None) -> None:
        for n, button in self.buttons.items():
            if n == number:
                button.configure(fg_color=Theme.PRIMARY, text_color=Theme.TEXT)
            else:
                button.configure(fg_color="transparent", text_color=Theme.MUTED)
        self.dashboard_button.configure(
            fg_color=Theme.PRIMARY if number is None else "transparent"
        )

    def show_dashboard(self) -> None:
        if self.active_placeholder is not None:
            self.active_placeholder.destroy()
            self.active_placeholder = None
        self.set_active(None)
        root = self.master
        root.dashboard.grid(row=0, column=0, sticky="nsew")

    def request_materi(self, number: int) -> None:
        self.master.show_materi(number)

    def show_placeholder(self, content, number: int) -> None:
        if self.active_placeholder is not None:
            self.active_placeholder.destroy()
        modules = {
            1: (materi_01, materi_01.simulate_population),
            2: (materi_02, materi_02.simulate_service),
            3: (materi_03, materi_03.simulate_inventory),
            4: (materi_04, materi_04.simulate_comparison),
            5: (materi_05, materi_05.sample_distribution),
            6: (materi_06, materi_06.generate_random_numbers),
            7: (materi_07, materi_07.estimate_pi),
            8: (materi_08, materi_08.simulate_des),
            9: (materi_09, materi_09.simulate_mm_c),
            10: (materi_10, materi_10.simulate_reorder_inventory),
        }
        if number in modules:
            module, runner = modules[number]
            page = MateriPage(
                content,
                navigation=self,
                number=number,
                spec=module.SPEC,
                runner=runner,
            )
            page.grid(row=0, column=0, sticky="nsew")
            self.active_placeholder = page
            return
        page = ctk.CTkFrame(content, fg_color=Theme.BACKGROUND)
        page.grid(row=0, column=0, sticky="nsew", padx=30, pady=30)
        ctk.CTkLabel(
            page,
            text=f"MATERI {number:02d}",
            text_color=Theme.PRIMARY,
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w",
        ).pack(fill="x")
        ctk.CTkLabel(
            page,
            text=MATERI_TITLES[number - 1],
            text_color=Theme.TEXT,
            font=ctk.CTkFont(size=26, weight="bold"),
            anchor="w",
        ).pack(fill="x", pady=(8, 18))
        ctk.CTkFrame(
            page,
            fg_color=Theme.CARD,
            corner_radius=16,
            border_width=1,
            border_color=Theme.BORDER,
        ).pack(fill="both", expand=True)
        ctk.CTkLabel(
            page,
            text="Modul akan diimplementasikan pada tahap pengembangan berikutnya.",
            text_color=Theme.MUTED,
            font=ctk.CTkFont(size=15),
        ).place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkButton(
            page,
            text="Kembali ke Dashboard",
            width=180,
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            command=self.show_dashboard,
        ).place(relx=0.5, rely=0.62, anchor="center")
        self.active_placeholder = page

    def show_about(self) -> None:
        dialog = ctk.CTkToplevel(self)
        dialog.title("Tentang Aplikasi")
        dialog.geometry("480x300")
        dialog.transient(self.master)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text="Tentang Aplikasi",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=Theme.TEXT,
        ).pack(pady=(24, 10))
        ctk.CTkLabel(
            dialog,
            text=(
                "Aplikasi pembelajaran Simulasi dan Pemodelan\n"
                "dengan sepuluh modul interaktif berbasis Python.\n\n"
                "Dibangun untuk mata kuliah Simulasi Permodelan\n"
                "menggunakan CustomTkinter dan Matplotlib."
            ),
            justify="center",
            text_color=Theme.MUTED,
        ).pack(pady=10)
        ctk.CTkButton(
            dialog,
            text="Tutup",
            width=120,
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            command=dialog.destroy,
        ).pack(pady=16)
