import customtkinter as ctk

from app.dashboard import Dashboard
from app.navigation import NavigationController
from app.theme import Theme


class SimulationApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        Theme.apply(self)
        self.title("SIMULASI PERMODELAN")
        self.geometry("1280x820")
        self.minsize(1024, 680)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.navigation = NavigationController(
            self,
            on_exit=self.destroy,
        )
        self.navigation.grid(row=0, column=0, sticky="ns")

        self.content = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color=Theme.BACKGROUND,
        )
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.dashboard = Dashboard(
            self.content,
            on_open_materi=self.show_materi,
        )
        self.dashboard.grid(row=0, column=0, sticky="nsew")

    def show_materi(self, number: int) -> None:
        self.navigation.set_active(number)
        self.dashboard.grid_forget()
        self.navigation.show_placeholder(self.content, number)


def main() -> None:
    app = SimulationApp()
    app.mainloop()


if __name__ == "__main__":
    main()
