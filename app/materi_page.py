import inspect
from tkinter import END

import customtkinter as ctk
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.patches import Circle

from app.theme import Theme


class MateriPage(ctk.CTkFrame):
    def __init__(self, master, navigation, number: int, spec: dict, runner) -> None:
        super().__init__(master, fg_color=Theme.BACKGROUND)
        self.navigation = navigation
        self.number = number
        self.spec = spec
        self.runner = runner
        self.entries = {}
        self.field_labels = {}
        self.result_text = None
        self.canvas = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(
            self,
            text=f"MATERI {number:02d}",
            text_color=Theme.PRIMARY,
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="w",
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=26, pady=(18, 2))
        ctk.CTkLabel(
            self,
            text=spec["title"],
            text_color=Theme.TEXT,
            font=ctk.CTkFont(size=24, weight="bold"),
            anchor="w",
        ).grid(row=1, column=0, columnspan=2, sticky="w", padx=26, pady=(0, 14))

        left = ctk.CTkScrollableFrame(
            self,
            fg_color=Theme.CARD,
            corner_radius=14,
            border_width=1,
            border_color=Theme.BORDER,
        )
        left.grid(row=2, column=0, sticky="nsew", padx=(26, 8), pady=(0, 16))

        right = ctk.CTkFrame(
            self,
            fg_color=Theme.CARD,
            corner_radius=14,
            border_width=1,
            border_color=Theme.BORDER,
        )
        right.grid(row=2, column=1, sticky="nsew", padx=(8, 26), pady=(0, 16))
        right.grid_rowconfigure(0, weight=1)
        right.grid_columnconfigure(0, weight=1)

        self._build_left(left)
        self._build_right(right)

        nav = ctk.CTkFrame(self, fg_color="transparent")
        nav.grid(row=3, column=0, columnspan=2, sticky="ew", padx=26, pady=(0, 14))
        ctk.CTkButton(
            nav,
            text="Kembali",
            width=120,
            fg_color=Theme.CARD,
            hover_color=Theme.CARD_HOVER,
            command=navigation.show_dashboard,
        ).pack(side="left")
        if number > 1:
            ctk.CTkButton(
                nav,
                text="Materi Sebelumnya",
                width=150,
                fg_color=Theme.CARD,
                hover_color=Theme.CARD_HOVER,
                command=lambda: self.master.master.show_materi(number - 1),
            ).pack(side="left", padx=8)
        if number < 10:
            ctk.CTkButton(
                nav,
                text="Materi Selanjutnya",
                width=150,
                fg_color=Theme.PRIMARY,
                hover_color=Theme.PRIMARY_HOVER,
                command=lambda: self.master.master.show_materi(number + 1),
            ).pack(side="left")

    def _build_left(self, parent) -> None:
        self._label(parent, "Tujuan Pembelajaran")
        self._text(parent, self.spec["objective"])
        self._label(parent, "Teori")
        self._text(parent, self.spec["theory"])
        self._label(parent, "Konsep dan Rumus")
        self._text(parent, self.spec["formula"], mono=True)

        self._label(parent, "Parameter Simulasi")
        for label, default, kind in self.spec["fields"]:
            ctk.CTkLabel(
                parent,
                text=label,
                text_color=Theme.MUTED,
                anchor="w",
            ).pack(fill="x", padx=18, pady=(8, 2))
            field_label = parent.winfo_children()[-1]
            entry = ctk.CTkEntry(
                parent,
                height=34,
                border_color=Theme.BORDER,
                fg_color=Theme.SIDEBAR,
            )
            entry.insert(0, default)
            entry.pack(fill="x", padx=18)
            self.entries[label] = (entry, kind)
            self.field_labels[label] = field_label

        if self.number == 5:
            self.entries["Distribusi"][0].bind("<KeyRelease>", self.update_distribution_parameters)
            self.update_distribution_parameters()

        buttons = ctk.CTkFrame(parent, fg_color="transparent")
        buttons.pack(fill="x", padx=18, pady=14)
        ctk.CTkButton(
            buttons,
            text="Jalankan Simulasi",
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            command=self.run,
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))
        ctk.CTkButton(
            buttons,
            text="Reset",
            fg_color=Theme.CARD_HOVER,
            hover_color=Theme.BORDER,
            command=self.reset,
        ).pack(side="left", expand=True, fill="x", padx=(6, 0))

        self._label(parent, "Code Viewer")
        code_frame = ctk.CTkFrame(parent, fg_color=Theme.SIDEBAR, corner_radius=8)
        code_frame.pack(fill="x", padx=18, pady=(0, 10))
        code_text = ctk.CTkTextbox(code_frame, height=180, wrap="none", fg_color=Theme.SIDEBAR)
        code_text.pack(fill="both", expand=True, padx=2, pady=2)
        code_text.insert("1.0", inspect.getsource(self.runner))
        code_text.configure(state="disabled")
        ctk.CTkButton(
            code_frame,
            text="Copy Code",
            height=28,
            width=110,
            fg_color=Theme.CARD_HOVER,
            command=lambda: self.copy_code(code_text),
        ).pack(anchor="e", padx=8, pady=(0, 8))

        self._label(parent, "Hasil Simulasi")
        self.result_text = ctk.CTkTextbox(
            parent,
            height=180,
            fg_color=Theme.SIDEBAR,
            text_color=Theme.TEXT,
            wrap="word",
        )
        self.result_text.pack(fill="x", padx=18, pady=(0, 18))

    def _build_right(self, parent) -> None:
        graph_frame = ctk.CTkFrame(parent, fg_color="white", corner_radius=8)
        graph_frame.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)
        figure = Figure(figsize=(6.2, 4.8), dpi=100, facecolor="#FFFFFF")
        axis = figure.add_subplot(111)
        axis.text(0.5, 0.5, "Tekan Jalankan Simulasi", ha="center", va="center")
        axis.set_axis_off()
        self.figure = figure
        self.canvas = FigureCanvasTkAgg(figure, master=graph_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def _label(self, parent, text: str) -> None:
        ctk.CTkLabel(
            parent,
            text=text,
            text_color=Theme.PRIMARY,
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="w",
        ).pack(fill="x", padx=18, pady=(12, 4))

    def _text(self, parent, text: str, mono: bool = False) -> None:
        ctk.CTkTextbox(
            parent,
            height=70,
            fg_color=Theme.SIDEBAR,
            text_color=Theme.TEXT,
            font=ctk.CTkFont(family="Consolas" if mono else "Segoe UI", size=12),
            wrap="word",
        ).pack(fill="x", padx=18)
        textbox = parent.winfo_children()[-1]
        textbox.insert("1.0", text)
        textbox.configure(state="disabled")

    def parse_inputs(self) -> list:
        values = []
        for label, (entry, kind) in self.entries.items():
            raw = entry.get().strip()
            try:
                if kind == "int":
                    values.append(int(raw))
                elif kind == "float":
                    values.append(float(raw))
                else:
                    values.append(raw)
            except ValueError:
                raise ValueError(f"Parameter '{label}' harus berupa angka.")
        return values

    def update_distribution_parameters(self, _event=None) -> None:
        distribution = self.entries["Distribusi"][0].get().strip().lower()
        parameter_label = "Parameter 2"
        entry = self.entries[parameter_label][0]
        field_label = self.field_labels[parameter_label]
        if distribution in ("poisson", "exponential", "eksponensial"):
            entry.delete(0, END)
            entry.insert(0, "0")
            entry.configure(state="disabled")
            field_label.configure(text="Parameter 2 (tidak digunakan untuk distribusi ini)")
        else:
            entry.configure(state="normal")
            field_label.configure(text="Parameter 2")

    def run(self) -> None:
        try:
            values = self.parse_inputs()
            result = self.runner(*values)
            self.result_text.configure(state="normal")
            self.result_text.delete("1.0", END)
            self.result_text.insert("1.0", self.format_result(result))
            self.result_text.configure(state="disabled")
            self.draw_result(result)
        except (ValueError, OverflowError) as exc:
            self.result_text.configure(state="normal")
            self.result_text.delete("1.0", END)
            self.result_text.insert("1.0", f"Input tidak valid:\n{exc}")
            self.result_text.configure(state="disabled")

    def format_result(self, result) -> str:
        if self.number == 1:
            lines = ["Tabel populasi:"]
            for period, population in zip(result.periods, result.populations):
                lines.append(f"t={period:3d}  P={population:.2f}")
            lines.append(f"\nPopulasi akhir: {result.final_population:.2f}")
            return "\n".join(lines)
        if self.number == 2:
            lines = ["Pelanggan | Kedatangan | Mulai | Selesai"]
            for customer, arrival, start, finish in zip(
                result.customers, result.arrival_times, result.start_times, result.finish_times
            ):
                lines.append(f"{customer:9d} | {arrival:10.2f} | {start:5.2f} | {finish:7.2f}")
            lines.extend([
                f"\nWaktu pelayanan: {result.service_times[0]:.2f}",
                f"Total waktu proses: {result.total_process_time:.2f}",
                f"Pelanggan selesai: {result.completed_customers}",
            ])
            return "\n".join(lines)
        if self.number == 3:
            lines = ["Periode | Masuk | Permintaan | Stok | Tidak terpenuhi"]
            for period, incoming, demand, stock, unmet in zip(
                result.periods, result.incoming, result.demand, result.stock, result.unmet_demand
            ):
                lines.append(f"{period:7d} | {incoming:5.2f} | {demand:10.2f} | {stock:4.2f} | {unmet:15.2f}")
            lines.extend([
                f"\nTotal barang masuk: {result.total_incoming:.2f}",
                f"Total permintaan: {result.total_demand:.2f}",
                f"Stok akhir: {result.final_stock:.2f}",
            ])
            return "\n".join(lines)
        if self.number == 4:
            return "\n".join([
                "Empat karakteristik simulasi telah dijalankan:",
                f"Diskrit deterministik akhir: {result.deterministic_discrete[-1]:.4f}",
                f"Diskrit stokastik akhir: {result.stochastic_discrete[-1]:.4f}",
                f"Kontinu deterministik akhir: {result.deterministic_continuous[-1]:.4f}",
                f"GBM stokastik akhir: {result.stochastic_continuous[-1]:.4f}",
            ])
        if self.number == 5:
            return "\n".join([
                f"Distribusi: {result.name}",
                f"Mean empiris: {result.empirical_mean:.6f}",
                f"Mean teoritis: {result.theoretical_mean:.6f}",
                f"Variance empiris: {result.empirical_variance:.6f}",
                f"Variance teoritis: {result.theoretical_variance:.6f}",
                f"Std. deviasi empiris: {result.empirical_std:.6f}",
                f"Std. deviasi teoritis: {result.theoretical_std:.6f}",
            ])
        if self.number == 6:
            lcg = result.lcg_uniform
            py = result.python_uniform
            return "\n".join([
                "Urutan LCG: " + " ".join(str(int(v)) for v in result.lcg_values[:20]),
                "Urutan Python RNG: " + " ".join(f"{v:.6f}" for v in result.python_values[:20]),
                f"\nLCG min/maks: {lcg.min():.6f} / {lcg.max():.6f}",
                f"LCG mean/variance: {lcg.mean():.6f} / {lcg.var():.6f}",
                f"Python RNG min/maks: {py.min():.6f} / {py.max():.6f}",
                f"Python RNG mean/variance: {py.mean():.6f} / {py.var():.6f}",
                "\nKedua metode adalah pseudorandom; kualitas LCG tergantung parameter.",
            ])
        if self.number == 7:
            return "\n".join([
                f"Total titik: {result.total_points}",
                f"Titik di dalam lingkaran: {result.inside_count}",
                f"Titik di luar lingkaran: {result.outside_count}",
                f"Estimasi pi: {result.estimate:.8f}",
                f"Error absolut: {result.absolute_error:.8f}",
            ])
        if self.number == 8:
            lines = ["Pelanggan | Datang | Mulai | Selesai | Tunggu"]
            for customer, arrival, start, finish, wait in zip(
                range(1, len(result.waits) + 1),
                result.arrival_times,
                result.start_times,
                result.finish_times,
                result.waits,
            ):
                lines.append(
                    f"{customer:9d} | {arrival:6.3f} | {start:5.3f} | {finish:7.3f} | {wait:6.3f}"
                )
            lines.extend(["\nEvent Calendar log:", "Event | Jenis | Waktu | Pelanggan | Keterangan"])
            for event in result.event_log:
                lines.append(f"{event[0]:5d} | {event[1]:9s} | {event[2]:8.4f} | {event[3]:9d} | {event[4]}")
            lines.append(f"\nTotal waktu simulasi: {result.total_time:.4f}")
            return "\n".join(lines)
        if self.number == 9:
            if not result.stable:
                status = "Tidak stabil: lambda >= c × mu. Interpretasi tunak tidak valid."
            else:
                status = "Stabil: lambda < c × mu."
            return "\n".join([
                status,
                f"Rata-rata waktu tunggu Wq: {result.average_wait:.6f}",
                f"Rata-rata waktu dalam sistem W: {result.average_system_time:.6f}",
                f"Panjang antrean rata-rata Lq: {result.average_queue_length:.6f}",
                f"Jumlah dalam sistem rata-rata L: {result.average_in_system:.6f}",
                f"Utilisasi server: {result.utilization:.6f}",
                f"Total pelanggan dilayani: {result.served_count}",
                f"\nTeori Erlang C Wq: {result.theoretical_wait:.6f}",
                f"Teori Erlang C W: {result.theoretical_system_time:.6f}",
                f"Teori Erlang C Lq: {result.theoretical_queue_length:.6f}",
                f"Teori Erlang C L: {result.theoretical_in_system:.6f}",
                f"Teori Erlang C utilisasi: {result.theoretical_utilization:.6f}",
            ])
        if self.number == 10:
            lines = ["Hari | Permintaan | Masuk | Pemesanan | Stok | Tidak terpenuhi"]
            for day, demand, incoming, order, stock, unmet in zip(
                result.days, result.demand, result.incoming,
                result.order_quantity, result.stock, result.unmet
            ):
                lines.append(f"{day:4d} | {demand:10d} | {incoming:5.2f} | {order:9.2f} | {stock:4.2f} | {unmet:15.2f}")
            lines.extend([
                f"\nStok akhir: {result.final_stock:.2f}",
                f"Total permintaan: {result.total_demand:.2f}",
                f"Total permintaan tidak terpenuhi: {result.total_unmet:.2f}",
                f"Jumlah pemesanan: {result.order_count}",
            ])
            return "\n".join(lines)
        return str(result)

    def draw_result(self, result) -> None:
        self.figure.clear()
        axis = self.figure.add_subplot(111)
        if self.number == 1:
            axis.plot(result.periods, result.populations, color="#2563EB", marker="o", linewidth=2)
            axis.set_xlabel("Periode")
            axis.set_ylabel("Populasi")
        elif self.number == 2:
            axis.barh(
                result.customers,
                result.finish_times - result.start_times,
                left=result.start_times,
                color="#2563EB",
            )
            axis.set_xlabel("Waktu")
            axis.set_ylabel("Pelanggan")
        elif self.number == 3:
            axis.plot(result.periods, result.stock, color="#2563EB", marker="o", linewidth=2)
            if result.unmet_demand.any():
                axis2 = axis.twinx()
                axis2.bar(result.periods, result.unmet_demand, alpha=0.25, color="#EF4444")
                axis2.set_ylabel("Permintaan tidak terpenuhi")
            axis.set_xlabel("Periode")
            axis.set_ylabel("Stok")
        elif self.number == 4:
            axis.plot(result.time, result.deterministic_discrete, label="Diskrit deterministik")
            axis.plot(result.time, result.stochastic_discrete, label="Diskrit stokastik")
            axis.plot(result.time, result.deterministic_continuous, label="Kontinu Euler")
            axis.plot(result.time, result.stochastic_continuous, label="GBM stokastik")
            axis.set_xlabel("Waktu")
            axis.set_ylabel("Nilai")
            axis.legend(fontsize=8)
        elif self.number == 5:
            axis.hist(result.samples, bins=40, color="#2563EB", alpha=0.85, edgecolor="white")
            axis.axvline(result.theoretical_mean, color="#EF4444", linestyle="--", label="Mean teoritis")
            axis.axvline(result.empirical_mean, color="#22C55E", linestyle="-", label="Mean empiris")
            axis.set_xlabel("Nilai")
            axis.set_ylabel("Frekuensi")
            axis.legend(fontsize=8)
        elif self.number == 6:
            axis.hist(result.lcg_uniform, bins=40, alpha=0.65, label="LCG", color="#2563EB")
            axis.hist(result.python_uniform, bins=40, alpha=0.65, label="Python RNG", color="#22C55E")
            axis.set_xlabel("Bilangan seragam")
            axis.set_ylabel("Frekuensi")
            axis.legend()
        elif self.number == 7:
            inside = result.inside
            axis.scatter(result.x[inside], result.y[inside], s=3, color="#2563EB", label="Di dalam")
            axis.scatter(result.x[~inside], result.y[~inside], s=3, color="#EF4444", alpha=0.7, label="Di luar")
            circle = Circle((0, 0), 1, fill=False, linewidth=2, color="#111827")
            axis.add_patch(circle)
            axis.set_xlim(-1, 1)
            axis.set_ylim(-1, 1)
            axis.set_aspect("equal")
            axis.set_xlabel("x")
            axis.set_ylabel("y")
            axis.legend(markerscale=3, fontsize=8)
            convergence_axis = self.figure.add_subplot(122)
            convergence_axis.plot(
                result.convergence_points,
                result.convergence_estimates,
                color="#2563EB",
                linewidth=1,
            )
            convergence_axis.axhline(np.pi, color="#EF4444", linestyle="--", label="π")
            convergence_axis.set_xlabel("Jumlah sampel")
            convergence_axis.set_ylabel("Estimasi π")
            convergence_axis.legend(fontsize=8)
            axis.set_position([0.06, 0.18, 0.38, 0.68])
            convergence_axis.set_position([0.56, 0.18, 0.38, 0.68])
        elif self.number == 8:
            for index, wait in enumerate(result.waits):
                if wait > 0:
                    axis.broken_barh(
                        [(result.arrival_times[index], wait)],
                        (index + 0.5, 0.8),
                        facecolors="#F59E0B",
                        label="Waktu tunggu" if index == 0 else None,
                    )
                axis.broken_barh(
                    [(result.start_times[index], result.finish_times[index] - result.start_times[index])],
                    (index + 0.5, 0.8),
                    facecolors="#2563EB",
                    label="Pelayanan" if index == 0 else None,
                )
            axis.set_xlabel("Waktu")
            axis.set_ylabel("Pelanggan")
            axis.set_ylim(0.5, len(result.waits) + 0.5)
            axis.legend(fontsize=8)
        elif self.number == 9:
            labels = ["Wq", "W", "Lq", "L", "Utilisasi"]
            empirical = [
                result.average_wait,
                result.average_system_time,
                result.average_queue_length,
                result.average_in_system,
                result.utilization,
            ]
            x = np.arange(len(labels))
            axis.bar(x - 0.18, empirical, width=0.36, label="Simulasi", color="#2563EB")
            if result.stable:
                theoretical = [
                    result.theoretical_wait,
                    result.theoretical_system_time,
                    result.theoretical_queue_length,
                    result.theoretical_in_system,
                    result.theoretical_utilization,
                ]
                axis.bar(x + 0.18, theoretical, width=0.36, label="Teori", color="#22C55E")
            else:
                axis.text(
                    0.5,
                    0.95,
                    "Tidak stabil: teori steady-state tidak ditampilkan",
                    transform=axis.transAxes,
                    ha="center",
                    va="top",
                    fontsize=8,
                    color="#B91C1C",
                )
            axis.set_xticks(x, labels)
            axis.set_ylabel("Nilai")
            axis.legend(fontsize=8)
        elif self.number == 10:
            axis.plot(result.days, result.stock, color="#2563EB", marker="o", markevery=max(1, len(result.days)//20))
            axis2 = axis.twinx()
            axis2.bar(result.days, result.demand, alpha=0.20, color="#EF4444")
            axis.set_xlabel("Hari")
            axis.set_ylabel("Stok")
            axis2.set_ylabel("Permintaan")
        axis.grid(True, alpha=0.25)
        axis.set_title(self.spec["title"])
        self.figure.tight_layout()
        self.canvas.draw()

    def reset(self) -> None:
        for label, (entry, kind) in self.entries.items():
            default = next(default for field, default, field_kind in self.spec["fields"] if field == label)
            if self.number == 5 and label == "Parameter 2":
                entry.configure(state="normal")
            entry.delete(0, END)
            entry.insert(0, default)
        if self.number == 5:
            self.update_distribution_parameters()
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", END)
        self.result_text.configure(state="disabled")
        self.figure.clear()
        axis = self.figure.add_subplot(111)
        axis.clear()
        axis.text(0.5, 0.5, "Tekan Jalankan Simulasi", ha="center", va="center")
        axis.set_axis_off()
        self.canvas.draw()

    def copy_code(self, code_text) -> None:
        code_text.configure(state="normal")
        code = code_text.get("1.0", "end-1c")
        code_text.configure(state="disabled")
        self.clipboard_clear()
        self.clipboard_append(code)
