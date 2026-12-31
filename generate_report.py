"""Generate the academic PDF report from the current simulation implementation."""

from __future__ import annotations

from datetime import date
from pathlib import Path
import subprocess
import sys
from xml.sax.saxutils import escape

import numpy as np
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    Image,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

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


ROOT = Path(__file__).resolve().parent
SCREENSHOT_DIR = ROOT / "screenshots"
NIM = "[ISI NIM]"
STUDENT_NAME = "[ISI NAMA LENGKAP]"
COURSE = "Simulasi Permodelan"
CLASS_NAME = "R.02"
PROGRAM = "Informatika"
ACADEMIC_YEAR = "2026/2027"
PDF_NAME = (
    "Tugas_5_NIM_Nama_Lengkap_"
    "Simulasi_Permodelan_R.02.pdf"
)


class ReportDocument(BaseDocTemplate):
    def __init__(self, filename: Path, styles) -> None:
        super().__init__(
            str(filename),
            pagesize=A4,
            leftMargin=4 * cm,
            rightMargin=3 * cm,
            topMargin=3 * cm,
            bottomMargin=3 * cm,
            title="Tugas 5 - Laporan Aplikasi Simulasi Permodelan",
            author=STUDENT_NAME,
            subject="Laporan akademik aplikasi pembelajaran simulasi berbasis Python",
        )
        self.styles = styles
        frame = Frame(
            self.leftMargin,
            self.bottomMargin,
            self.width,
            self.height,
            id="body",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates(
            [
                PageTemplate(id="Cover", frames=frame, onPage=self.draw_cover_page),
                PageTemplate(id="Body", frames=frame, onPage=self.draw_body_page),
            ]
        )

    def draw_cover_page(self, canvas, document) -> None:
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#183153"))
        canvas.setLineWidth(1.2)
        canvas.line(4 * cm, 2.5 * cm, A4[0] - 3 * cm, 2.5 * cm)
        canvas.restoreState()

    def draw_body_page(self, canvas, document) -> None:
        canvas.saveState()
        if canvas.getPageNumber() > 1:
            page_number = canvas.getPageNumber() - 1
            canvas.setFont("Times-Roman", 9)
            canvas.setFillColor(colors.HexColor("#526174"))
            canvas.drawCentredString(A4[0] / 2, 1.65 * cm, str(page_number))
            canvas.setStrokeColor(colors.HexColor("#D4DCE7"))
            canvas.line(4 * cm, 2.1 * cm, A4[0] - 3 * cm, 2.1 * cm)
        canvas.restoreState()

    def afterFlowable(self, flowable) -> None:
        if not isinstance(flowable, Paragraph):
            return
        style_name = flowable.style.name
        if style_name not in ("ChapterTitle", "SectionTitle", "MateriaTitle", "AppendixTitle"):
            return
        level = {
            "ChapterTitle": 0,
            "SectionTitle": 1,
            "MateriaTitle": 2,
            "AppendixTitle": 0,
        }[style_name]
        text = flowable.getPlainText()
        self.notify("TOCEntry", (level, text, self.page - 1))


class Arrow(Flowable):
    def __init__(self, width: float = 30, height: float = 20) -> None:
        super().__init__()
        self.width = width
        self.height = height

    def draw(self) -> None:
        self.canv.setStrokeColor(colors.HexColor("#315B8A"))
        self.canv.setFillColor(colors.HexColor("#315B8A"))
        self.canv.line(2, self.height / 2, self.width - 7, self.height / 2)
        self.canv.line(self.width - 7, self.height / 2, self.width - 12, self.height / 2 + 4)
        self.canv.line(self.width - 7, self.height / 2, self.width - 12, self.height / 2 - 4)


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="BodyAcademic",
            parent=styles["Normal"],
            fontName="Times-Roman",
            fontSize=12,
            leading=18,
            alignment=TA_JUSTIFY,
            spaceAfter=7,
            firstLineIndent=0,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodyLeft",
            parent=styles["BodyAcademic"],
            alignment=TA_LEFT,
            firstLineIndent=0,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverTitle",
            fontName="Times-Bold",
            fontSize=22,
            leading=30,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#102A4C"),
            spaceAfter=15,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverSubtitle",
            fontName="Times-Italic",
            fontSize=15,
            leading=22,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#375574"),
            spaceAfter=28,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ChapterTitle",
            fontName="Times-Bold",
            fontSize=16,
            leading=22,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#102A4C"),
            spaceBefore=5,
            spaceAfter=18,
            keepWithNext=True,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionTitle",
            fontName="Times-Bold",
            fontSize=13,
            leading=18,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#173A63"),
            spaceBefore=10,
            spaceAfter=7,
            keepWithNext=True,
        )
    )
    styles.add(
        ParagraphStyle(
            name="MateriaTitle",
            fontName="Times-Bold",
            fontSize=13,
            leading=18,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#173A63"),
            spaceBefore=12,
            spaceAfter=7,
            keepWithNext=True,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AppendixTitle",
            fontName="Times-Bold",
            fontSize=15,
            leading=20,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#102A4C"),
            spaceBefore=5,
            spaceAfter=16,
            keepWithNext=True,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SmallAcademic",
            fontName="Times-Roman",
            fontSize=9,
            leading=12,
            alignment=TA_LEFT,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CodeAcademic",
            fontName="Courier",
            fontSize=8.5,
            leading=11,
            alignment=TA_LEFT,
            leftIndent=6,
            rightIndent=6,
            backColor=colors.HexColor("#F2F5F8"),
            borderColor=colors.HexColor("#D8E0EA"),
            borderWidth=0.4,
            borderPadding=6,
            spaceBefore=4,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="TOCLevel0",
            fontName="Times-Bold",
            fontSize=11,
            leading=17,
            leftIndent=0,
            firstLineIndent=0,
            spaceBefore=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="TOCLevel1",
            fontName="Times-Roman",
            fontSize=10,
            leading=15,
            leftIndent=14,
            firstLineIndent=0,
        )
    )
    styles.add(
        ParagraphStyle(
            name="TOCLevel2",
            fontName="Times-Roman",
            fontSize=9,
            leading=13,
            leftIndent=28,
            firstLineIndent=0,
        )
    )
    return styles


def p(text: str, style, styles):
    return Paragraph(text, styles[style])


def safe(text: object) -> str:
    return escape(str(text))


def make_table(rows, widths, styles, header=True, font_size=9):
    wrapped = []
    for row_index, row in enumerate(rows):
        wrapped_row = []
        for value in row:
            if isinstance(value, Flowable):
                wrapped_row.append(value)
            else:
                wrapped_row.append(
                    Paragraph(
                        safe(value),
                        styles["SmallAcademic"]
                        if row_index > 0 or not header
                        else ParagraphStyle(
                            "TableHeaderCell",
                            parent=styles["SmallAcademic"],
                            fontName="Times-Bold",
                            fontSize=font_size,
                            textColor=colors.white,
                        ),
                    )
                )
        wrapped.append(wrapped_row)
    table = Table(wrapped, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#AAB7C5")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        commands.extend(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ]
        )
    for row_index in range(1 if header else 0, len(rows)):
        if row_index % 2 == 0:
            commands.append(
                ("BACKGROUND", (0, row_index), (-1, row_index), colors.HexColor("#F2F5F8"))
            )
    table.setStyle(TableStyle(commands))
    return table


def box_diagram(kind: str) -> Drawing:
    drawing = Drawing(500, 148)
    node_color = colors.HexColor("#EAF1F8")
    edge_color = colors.HexColor("#315B8A")
    text_color = colors.HexColor("#102A4C")

    def box(x, y, width, height, label):
        drawing.add(
            Rect(
                x,
                y,
                width,
                height,
                rx=6,
                ry=6,
                fillColor=node_color,
                strokeColor=edge_color,
                strokeWidth=1,
            )
        )
        lines = label.split("\n")
        start_y = y + height / 2 + (len(lines) - 1) * 5
        for line_index, line in enumerate(lines):
            drawing.add(
                String(
                    x + width / 2,
                    start_y - line_index * 11,
                    line,
                    textAnchor="middle",
                    fontName="Times-Roman",
                    fontSize=8,
                    fillColor=text_color,
                )
            )

    def arrow(x1, y1, x2, y2):
        drawing.add(Line(x1, y1, x2, y2, strokeColor=edge_color, strokeWidth=1.2))
        drawing.add(Polygon([x2, y2, x2 - 6, y2 + 3, x2 - 6, y2 - 3], fillColor=edge_color))

    if kind == "architecture":
        box(2, 56, 90, 42, "Pengguna")
        box(130, 48, 120, 58, "GUI\nmain.py + app/")
        box(290, 48, 105, 58, "Runner\nmodules/")
        box(430, 48, 68, 58, "Hasil\nTabel + grafik")
        arrow(92, 77, 130, 77)
        arrow(250, 77, 290, 77)
        arrow(395, 77, 430, 77)
        box(273, 8, 140, 27, "NumPy / random / heapq")
        arrow(343, 35, 343, 48)
        drawing.add(
            String(
                250,
                127,
                "Pemisahan antarmuka, algoritma simulasi, dan visualisasi",
                textAnchor="middle",
                fontName="Times-Italic",
                fontSize=9,
                fillColor=text_color,
            )
        )
    else:
        box(5, 76, 80, 40, "Dashboard")
        box(110, 76, 92, 40, "Pilih materi")
        box(228, 76, 90, 40, "Isi parameter")
        box(343, 76, 90, 40, "Validasi")
        box(343, 15, 90, 40, "Jalankan")
        box(228, 15, 90, 40, "Hasil + grafik")
        box(110, 15, 92, 40, "Reset / kembali")
        arrow(85, 96, 110, 96)
        arrow(202, 96, 228, 96)
        arrow(318, 96, 343, 96)
        arrow(388, 76, 388, 55)
        arrow(343, 35, 318, 35)
        arrow(228, 35, 202, 35)
    return drawing


MODULES = [
    (1, "Konsep Dasar Simulasi dan Pemodelan", materi_01, materi_01.simulate_population),
    (2, "Konsep Sistem dan Identifikasi Masalah", materi_02, materi_02.simulate_service),
    (3, "Pemodelan Sistem", materi_03, materi_03.simulate_inventory),
    (4, "Klasifikasi dan Metode Simulasi", materi_04, materi_04.simulate_comparison),
    (5, "Probabilitas dan Distribusi Probabilitas", materi_05, materi_05.sample_distribution),
    (6, "Bilangan Acak dan Random Number Generation", materi_06, materi_06.generate_random_numbers),
    (7, "Simulasi Monte Carlo", materi_07, materi_07.estimate_pi),
    (8, "Discrete Event Simulation (DES)", materi_08, materi_08.simulate_des),
    (9, "Pemodelan Sistem Antrean (M/M/c)", materi_09, materi_09.simulate_mm_c),
    (10, "Implementasi Model Simulasi (s, S)", materi_10, materi_10.simulate_reorder_inventory),
]


MODULE_DETAILS = {
    1: {
        "objective": "Memahami model sebagai representasi sistem nyata melalui pertumbuhan populasi diskrit.",
        "theory": "Populasi pada periode berikutnya ditentukan oleh populasi saat ini dan laju pertumbuhan tetap. Tidak ada randomness pada modul ini.",
        "formula": "P(t+1) = P(t) × (1 + r);  P(t) = P(0) × (1 + r)^t",
        "variables": "P(t): populasi periode t; P(0): populasi awal; r: laju pertumbuhan per periode; t: indeks periode.",
        "pseudo": "baca P0, r, T; P[0] = P0; ulang t=0..T-1: P[t+1] = P[t] × (1+r); keluarkan deret dan P[T].",
        "source": "modules/materi_01.py — simulate_population",
        "code": "values.append(values[-1] * (1.0 + growth_rate))",
        "execution": "Memvalidasi P0 tidak negatif, r > -1, dan jumlah periode integer non-negatif; lalu menerapkan rekursi satu periode demi satu periode.",
        "output": "Tabel P pada t=0 sampai T, nilai akhir, dan grafik populasi terhadap periode.",
        "interpretation": "Dengan r positif populasi meningkat secara geometrik. Nilai pecahan dipertahankan sebagai besaran model, bukan dibulatkan menjadi jumlah individu.",
        "default": "P0=100; r=0.05; periode=20.",
    },
    2: {
        "objective": "Mengidentifikasi input, proses, output, entitas pelanggan, dan satu server.",
        "theory": "Kedatangan bersifat berjarak tetap; server melayani satu pelanggan pada satu waktu. Pelanggan berikutnya mulai setelah kedatangan dan selesainya pelanggan sebelumnya.",
        "formula": "S_i = max(A_i, C_(i-1)); C_i = S_i + s; W_i = S_i - A_i",
        "variables": "A_i: waktu kedatangan pelanggan i; S_i: mulai pelayanan; C_i: selesai pelayanan; s: durasi pelayanan tetap; W_i: waktu tunggu.",
        "pseudo": "A_i = (i-1) × interval; untuk tiap i: mulai = max(A_i, selesai sebelumnya); selesai = mulai + waktu pelayanan.",
        "source": "modules/materi_02.py — simulate_service",
        "code": "start_times[index] = max(arrival_times[index], previous_finish)",
        "execution": "Membentuk waktu kedatangan teratur, menghitung start/finish secara FIFO, dan memeriksa semua durasi/waktu berada dalam rentang finite.",
        "output": "Jadwal kedatangan, mulai dan selesai, durasi pelayanan, pelanggan selesai, total waktu proses dan grafik interval pelayanan.",
        "interpretation": "Jika interval kedatangan lebih pendek daripada durasi pelayanan, waktu tunggu meningkat. Ini model deterministik satu server, bukan simulasi distribusi acak.",
        "default": "Pelanggan=8; interval kedatangan=2; pelayanan=3.",
    },
    3: {
        "objective": "Menerjemahkan neraca persediaan sederhana menjadi stok per periode.",
        "theory": "Penerimaan barang ditambahkan ke stok sebelum permintaan dikurangi. Permintaan yang tidak dapat dilayani dicatat sebagai unmet demand.",
        "formula": "Available_t = Stock_(t-1) + Incoming_t; Stock_t = max(Available_t - Demand_t, 0); Unmet_t = max(Demand_t - Available_t, 0)",
        "variables": "Stock_(t-1): stok awal periode; Incoming_t: barang masuk; Demand_t: permintaan; Stock_t: stok akhir; Unmet_t: permintaan tak terpenuhi.",
        "pseudo": "stok = stok_awal; ulang setiap periode: tersedia = stok + masuk; tidak_terpenuhi = max(permintaan - tersedia,0); stok = max(tersedia-permintaan,0).",
        "source": "modules/materi_03.py — simulate_inventory",
        "code": "available = stock + incoming_array[index]\\nunmet_array[index] = max(demand_array[index] - available, 0.0)\\nstock = max(available - demand_array[index], 0.0)",
        "execution": "Mengulangi nilai masuk dan permintaan konstan selama jumlah periode, sambil menjaga stok tidak negatif dan memeriksa overflow.",
        "output": "Stok, masuk, permintaan, unmet demand per periode serta total masuk/permintaan dan stok akhir.",
        "interpretation": "Neraca memenuhi stok akhir = stok awal + total masuk - permintaan yang berhasil dipenuhi. Unmet demand tidak dibawa sebagai backorder.",
        "default": "Stok awal=100; masuk=30/periode; permintaan=25/periode; periode=12.",
    },
    4: {
        "objective": "Membandingkan deterministik/stokastik dan diskrit/kontinu melalui empat lintasan.",
        "theory": "Lintasan diskrit deterministik menggunakan compounding per langkah; stokastik diskrit menambahkan jumlah kedatangan Poisson; deterministik kontinu memakai Euler; GBM memakai normal standard pada tiap langkah.",
        "formula": "Diskrit: P[k+1]=P[k](1+r)^dt; Poisson: N[k+1]=N[k]+Poisson(r dt); Euler: P[k+1]=P[k](1+r dt); GBM: P[k+1]=P[k]exp((r-σ²/2)dt+σ√dt Z_k)",
        "variables": "r: laju; dt: durasi/langkah; σ: volatilitas; Z_k: N(0,1); P/N: nilai/akumulasi lintasan.",
        "pseudo": "dt=T/n; bangkitkan count Poisson dan normal dengan seed; update compounding, jumlah count, Euler, dan GBM untuk setiap langkah.",
        "source": "modules/materi_04.py — simulate_comparison",
        "code": "poisson_counts = rng.poisson(poisson_rate, steps)\\ndeterministic_continuous[i + 1] = deterministic_continuous[i] * euler_factor\\nstochastic_continuous[i + 1] = stochastic_continuous[i] * math.exp(...)",
        "execution": "Parameter positif/hingga diperiksa; satu numpy Generator(seed) memasok sampel Poisson dan normal. Hasil overflow/underflow ditolak.",
        "output": "Empat seri waktu dan grafik perbandingan. Komponen stokastik dapat diulang dengan seed yang sama.",
        "interpretation": "Poisson di sini berarti akumulasi kedatangan dengan laju r, bukan pertumbuhan proporsional. GBM adalah diskretisasi numerik eksponensial.",
        "default": "Nilai awal=100; r=0.08; durasi=10; langkah=100; σ=0.20; seed=42.",
    },
    5: {
        "objective": "Membandingkan statistik sampel dengan momen teoretis lima distribusi.",
        "theory": "Sampel dibuat dengan numpy.random Generator; varians empiris dihitung sebagai population variance (ddof=0).",
        "formula": "Uniform(a,b): μ=(a+b)/2, Var=(b-a)^2/12; Normal: μ,σ²; Binomial(n,p): np,np(1-p); Poisson(λ): λ,λ; Exponential(scale β): β,β².",
        "variables": "n_sampel: banyak pengamatan; a,b: batas uniform; μ,σ: normal; n,p: binomial; λ: Poisson; β: skala eksponensial; seed: keadaan awal RNG.",
        "pseudo": "pilih distribusi dan parameter; validasi; samples = RNG sampler; hitung mean, variance, std; bandingkan dengan momen teoritis.",
        "source": "modules/materi_05.py — sample_distribution",
        "code": "samples = rng.normal(mean, std, sample_count)\\nempirical_variance = float(np.var(samples, ddof=0))",
        "execution": "Pilihan distribusi teks dan parameter menentukan sampler. Parameter kedua dinonaktifkan pada GUI untuk Poisson dan eksponensial.",
        "output": "Histogram, mean/variance/std empiris dan teoretis.",
        "interpretation": "Statistik empiris tidak harus sama persis dengan teori; selisih sampling umumnya menyusut saat ukuran sampel membesar.",
        "default": "Normal(μ=0, σ=1); sampel=5000; seed=42.",
    },
    6: {
        "objective": "Memahami LCG dan pembanding random.Random sebagai pseudorandom generator.",
        "theory": "LCG menghasilkan urutan deterministik dengan state modular; U=X/m berada di [0,1). Python Random menghasilkan nilai uniform pseudorandom.",
        "formula": "X_(n+1)=(aX_n+c) mod m; U_n=X_n/m",
        "variables": "X_n: state integer; a: multiplier; c: increment; m: modulus positif; seed: state awal; U_n: nilai ternormalisasi.",
        "pseudo": "X=seed; ulang sebanyak count: X=(aX+c) mod m; simpan X dan X/m; bangkitkan pembanding dengan random.Random(seed).",
        "source": "modules/materi_06.py — generate_random_numbers",
        "code": "x = (int(multiplier) * x + int(increment)) % int(modulus)\\nlcg_uniform[i] = x / modulus\\npython_uniform = np.asarray([python_rng.random() for _ in range(count)], dtype=float)",
        "execution": "Validasi rentang seed, parameter integer, modulus > 0, serta batas representasi int64.",
        "output": "Urutan state LCG, histogram kedua seri, min/max, mean dan variance.",
        "interpretation": "Kedua seri pseudorandom, bukan random sejati. Kualitas LCG bergantung parameter dan periode tidak dijamin penuh.",
        "default": "seed=42; a=1664525; c=1013904223; m=4294967296; count=1000.",
    },
    7: {
        "objective": "Mengestimasi π dari rasio titik pada seperempat/lingkaran terhadap persegi.",
        "theory": "Untuk titik uniform pada persegi [-1,1]^2, probabilitas berada di lingkaran satuan adalah π/4.",
        "formula": "π_hat=4 × N_dalam/N_total; error=|π_hat-π|",
        "variables": "x,y: koordinat uniform; N_dalam: titik dengan x²+y²≤1; N_total: seluruh sampel.",
        "pseudo": "bangkitkan x,y; tandai inside bila x²+y²≤1; jumlahkan; hitung 4×inside/n; hitung estimasi kumulatif.",
        "source": "modules/materi_07.py — estimate_pi",
        "code": "inside = x * x + y * y <= 1.0\\nestimate = 4.0 * inside_count / sample_count\\nconvergence = 4.0 * cumulative_inside / points",
        "execution": "Generator NumPy dengan seed tetap menghasilkan koordinat; setiap prefiks sampel memberi satu nilai pada kurva konvergensi.",
        "output": "Titik di dalam/luar, estimasi π, error absolut, scatter dan grafik konvergensi.",
        "interpretation": "Estimasi konsisten secara statistik, tetapi untuk sampel tertentu tidak dijamin setiap penambahan titik memperkecil error.",
        "default": "Sampel=10000; seed=42.",
    },
    8: {
        "objective": "Mensimulasikan satu server dengan jam simulasi dan event calendar.",
        "theory": "Waktu antar kedatangan dan waktu pelayanan dieksponensial; heapq mengambil timestamp terawal; antrean menunggu FIFO.",
        "formula": "W_i=S_i-A_i; event next = min(timestamp); S_i = waktu departure server jika pelanggan menunggu.",
        "variables": "A_i: waktu arrival; S_i: waktu mulai; C_i: selesai; W_i: menunggu; event kind 0=arrival dan 1=departure.",
        "pseudo": "jadwalkan arrival; ambil event terkecil dari heap; arrival memulai service atau masuk queue; departure melayani queue[0] atau membebaskan server.",
        "source": "modules/materi_08.py — simulate_des",
        "code": "heapq.heappush(events, (clock, 0, customer))\\ntime, kind, customer = heapq.heappop(events)\\nnext_customer = queue.pop(0)",
        "execution": "Semua arrival dan departure aktif masuk calendar; service baru dijadwalkan saat server idle atau departure membebaskan server.",
        "output": "Event log terurut, arrival/start/finish/wait per pelanggan, total waktu dan timeline antre/pelayanan.",
        "interpretation": "Nilai kinerja berubah antar-seed; urutan proses ditentukan timestamp, bukan nomor pelanggan.",
        "default": "20 pelanggan; mean antar-kedatangan=2; mean pelayanan=1.5; seed=42.",
    },
    9: {
        "objective": "Mengukur metrik M/M/c dan membandingkannya dengan teori Erlang C.",
        "theory": "Kedatangan Poisson, pelayanan eksponensial independen, c server, FIFO, kapasitas antrean tidak terbatas; stabil bila lambda kurang dari c kali mu.",
        "formula": "a=λ/μ; ρ=λ/(cμ); Lq=C×λ/(cμ-λ); Wq=Lq/λ; W=Wq+1/μ; L=λW.",
        "variables": "λ: arrival rate; μ: service rate per server; c: server count; C: probabilitas menunggu Erlang C; Wq,W,Lq,L: metrik kinerja.",
        "pseudo": "jadwalkan arrival; event heap arrival/departure; server tersedia mulai service; selain itu FIFO; integrasikan queue dan system count terhadap waktu; hitung teori Erlang C.",
        "source": "modules/materi_09.py — simulate_mm_c dan erlang_c",
        "code": "queue_area += len(queue) * elapsed\\nsystem_area += (len(queue) + busy) * elapsed\\nutilization = busy_area / (server_count * total_time)",
        "execution": "Area di bawah jumlah antrean/system/server sibuk dihitung selama horizon dari t=0 sampai departure terakhir. Jika tidak stabil, teori memberi infinity.",
        "output": "Empiris Wq/W/Lq/L/utilization dan served count; metrik teoritis Erlang C; grafik perbandingan.",
        "interpretation": "Simulasi finite-run dapat berbeda dari teori steady-state, terutama karena variasi sampel dan kondisi awal transien.",
        "default": "1000 pelanggan; λ=0.8; μ=1.0; c=1; seed=42.",
    },
    10: {
        "objective": "Mengintegrasikan permintaan Poisson dan kebijakan pemesanan ulang (s,S).",
        "theory": "Permintaan harian bersifat Poisson; jika posisi persediaan mencapai s, pesan agar posisi stok dan pipeline menuju S. Permintaan yang tidak tercukupi dicatat sebagai lost sales.",
        "formula": "IP=stok tersedia+pesanan dalam perjalanan; jika IP≤s maka Q=S-IP; unmet=max(demand-stock,0).",
        "variables": "IP: inventory position; s: reorder point; S: order-up-to level; Q: jumlah order; L: lead time; λ_d: mean demand per day.",
        "pseudo": "setiap hari: terima order jatuh tempo; generate demand; penuhi dari stok; hitung IP termasuk pipeline; jika IP≤s pesan S-IP dengan kedatangan hari+L.",
        "source": "modules/materi_10.py — simulate_reorder_inventory",
        "code": "pending = sum(pending_orders.values())\\ninventory_position = stock + pending\\narrival_day = day + lead_time",
        "execution": "Receipt diproses di awal hari; demand dikurangi berikutnya; pemesanan dicatat setelah demand dan dijadwalkan pada hari indeks + lead_time.",
        "output": "Stok, demand, receipt, order quantity, unmet demand per hari, total permintaan/unmet, stok akhir dan jumlah order.",
        "interpretation": "Pipeline masuk ke posisi persediaan sehingga tidak mengulang order yang sama ketika order masih berjalan. Order yang tiba setelah horizon tidak tercatat sebagai receipt.",
        "default": "Stok=100; s=30; S=100; mean demand=8; lead time=3 hari; horizon=365 hari; seed=42.",
    },
}


def run_default_examples():
    sample_results = {}
    for number, _title, _module, runner in MODULES:
        spec = _module.SPEC
        parameters = []
        for _label, default, kind in spec["fields"]:
            if kind == "int":
                parameters.append(int(default))
            elif kind == "float":
                parameters.append(float(default))
            else:
                parameters.append(default)
        sample_results[number] = runner(*parameters)
    return sample_results


def result_summary(number: int, result) -> list[str]:
    if number == 1:
        return [
            f"Populasi akhir pada periode {result.periods[-1]}: {result.final_population:.6f}.",
            f"Contoh awal deret: {', '.join(f'{v:.2f}' for v in result.populations[:4])}.",
        ]
    if number == 2:
        return [
            f"Pelanggan selesai: {result.completed_customers}; total waktu proses: {result.total_process_time:.6f}.",
            f"Waktu tunggu rata-rata: {float(np.mean(result.start_times - result.arrival_times)):.6f}.",
        ]
    if number == 3:
        return [
            f"Total masuk: {result.total_incoming:.2f}; total permintaan: {result.total_demand:.2f}.",
            f"Stok akhir: {result.final_stock:.2f}; unmet demand total: {float(result.unmet_demand.sum()):.2f}.",
        ]
    if number == 4:
        return [
            f"Nilai akhir diskrit deterministik: {result.deterministic_discrete[-1]:.6f}.",
            f"Nilai akhir akumulasi Poisson: {result.stochastic_discrete[-1]:.6f}.",
            f"Nilai akhir Euler: {result.deterministic_continuous[-1]:.6f}; nilai akhir GBM: {result.stochastic_continuous[-1]:.6f}.",
        ]
    if number == 5:
        return [
            f"Normal(0,1), n={len(result.samples)}; mean empiris/teori: {result.empirical_mean:.6f}/{result.theoretical_mean:.6f}.",
            f"Variance empiris/teori: {result.empirical_variance:.6f}/{result.theoretical_variance:.6f}.",
        ]
    if number == 6:
        return [
            f"LCG: min={result.lcg_uniform.min():.6f}, max={result.lcg_uniform.max():.6f}, mean={result.lcg_uniform.mean():.6f}.",
            f"Python RNG: min={result.python_uniform.min():.6f}, max={result.python_uniform.max():.6f}, mean={result.python_uniform.mean():.6f}.",
            f"20 nilai state LCG pertama: {', '.join(str(int(v)) for v in result.lcg_values[:20])}.",
        ]
    if number == 7:
        return [
            f"Titik di dalam/luar: {result.inside_count}/{result.outside_count} dari {result.total_points}.",
            f"Estimasi π: {result.estimate:.8f}; error absolut: {result.absolute_error:.8f}.",
        ]
    if number == 8:
        return [
            f"Pelanggan disimulasikan: {len(result.waits)}; event log: {len(result.event_log)} kejadian.",
            f"Waktu tunggu rata-rata: {float(np.mean(result.waits)):.6f}; total waktu simulasi: {result.total_time:.6f}.",
        ]
    if number == 9:
        return [
            f"Status stabil: {result.stable}; pelanggan dilayani: {result.served_count}.",
            f"Empiris Wq/W: {result.average_wait:.6f}/{result.average_system_time:.6f}; teori Wq/W: {result.theoretical_wait:.6f}/{result.theoretical_system_time:.6f}.",
            f"Empiris Lq/L: {result.average_queue_length:.6f}/{result.average_in_system:.6f}; utilisasi: {result.utilization:.6f} (teori {result.theoretical_utilization:.6f}).",
        ]
    return [
        f"Hari simulasi: {len(result.days)}; jumlah order: {result.order_count}.",
        f"Permintaan total/unmet: {result.total_demand:.0f}/{result.total_unmet:.0f}; stok akhir: {result.final_stock:.2f}.",
    ]


def architecture_section(story, styles):
    story.append(p("2.3 Arsitektur Aplikasi", "SectionTitle", styles))
    story.append(
        p(
            "Aplikasi memisahkan antarmuka dari proses simulasi. main.py membentuk jendela dan menghubungkan dashboard "
            "serta controller navigasi. MateriPage mengumpulkan input, memanggil fungsi runner dari modules/, "
            "kemudian memakai objek hasil yang sama untuk teks dan grafik.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(box_diagram("architecture"))
    story.append(
        p(
            "Gambar 1. Diagram arsitektur aplikasi. RNG dan struktur event digunakan oleh materi yang memerlukan randomness.",
            "SmallAcademic",
            styles,
        )
    )
    story.append(p("2.4 Struktur Folder dan File", "SectionTitle", styles))
    folder_rows = [
        ["Lokasi", "Peran aktual"],
        ["main.py", "Entry point CustomTkinter dan pembentukan jendela aplikasi."],
        ["app/", "Dashboard, navigasi, theme, widgets, dan MateriPage generik."],
        ["modules/materi_01.py–materi_10.py", "Spesifikasi materi dan fungsi simulasi/data result."],
        ["simulation/", "Saat ini hanya memiliki __init__.py; algoritma aktual ditempatkan di modules/."],
        ["tests/", "Unit test algoritma untuk materi 1–10 serta test struktur tahap awal."],
        ["docs/", "Rumus/pseudocode dan audit algoritma."],
        ["screenshots/", "Folder ada, tetapi belum berisi screenshot aplikasi pada saat laporan dibuat."],
        ["requirements.txt", "Batas versi dependency aplikasi, pytest, dan ReportLab untuk laporan."],
        ["generate_report.py", "Source generator PDF ini; menghasilkan output dari fungsi simulasi aktual."],
    ]
    story.append(make_table(folder_rows, [4.1 * cm, 9.9 * cm], styles))
    story.append(p("2.5 Desain Antarmuka", "SectionTitle", styles))
    story.append(
        p(
            "Dashboard menggunakan dark mode, sidebar, kartu sepuluh materi dan kartu identitas. Halaman materi "
            "menampilkan teori, rumus, input, tombol Jalankan/Reset, Code Viewer dan hasil. Matplotlib menampilkan "
            "grafik pada panel kanan. Code Viewer memakai inspect.getsource untuk fungsi runner; tidak ada syntax "
            "highlighting. Untuk Materi 9, helper erlang_c tidak disertakan bersama fungsi runner yang ditampilkan.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("2.6 Alur Navigasi Aplikasi", "SectionTitle", styles))
    story.append(box_diagram("flow"))
    story.append(
        p(
            "Gambar 2. Alur pemilihan materi, validasi input dan eksekusi. Materi 5 menyesuaikan parameter kedua "
            "untuk Poisson/eksponensial; tombol navigasi menghubungkan materi sebelumnya/berikutnya.",
            "SmallAcademic",
            styles,
        )
    )
    story.append(p("2.7 Penjelasan Fitur", "SectionTitle", styles))
    for text in [
        "Dashboard: judul, subjudul, identitas, sepuluh kartu pembelajaran, Tentang Aplikasi, dan Keluar.",
        "Navigasi: sidebar materi dan tombol kembali/prev/next pada halaman materi.",
        "Input dan validasi: parameter dibaca dari entry dan diteruskan ke fungsi runner; error ValueError/OverflowError ditampilkan.",
        "Code Viewer: kode fungsi runner aktual dapat disalin, namun tidak menjalankan kode dari widget.",
        "Hasil: tabel teks dan grafik berasal dari result object yang sama.",
        "Reset: mengembalikan default parameter, membersihkan hasil serta grafik.",
    ]:
        story.append(p("• " + safe(text), "BodyLeft", styles))


def material_section(story, styles, number, title, module, result):
    details = MODULE_DETAILS[number]
    story.append(p(f"Materi {number}. {title}", "MateriaTitle", styles))
    rows = [
        ["Aspek", "Uraian berdasarkan implementasi"],
        ["Tujuan simulasi", details["objective"]],
        ["Landasan teori", details["theory"]],
        ["Penjelasan model", details["interpretation"]],
        ["Rumus matematis", details["formula"]],
        ["Keterangan variabel", details["variables"]],
        ["Algoritma/pseudocode", details["pseudo"]],
        ["Implementasi Python", details["source"]],
        ["Parameter input default", details["default"]],
        ["Proses eksekusi", details["execution"]],
        ["Output simulasi", details["output"]],
    ]
    rows[7][1] = details["source"]
    story.append(make_table(rows, [3.25 * cm, 10.75 * cm], styles, font_size=8.5))
    story.append(Spacer(1, 5))
    code = safe(details["code"]).replace("\n", "<br/>")
    story.append(p(f"<b>Cuplikan kode aktual:</b><br/>{code}", "CodeAcademic", styles))
    story.append(p("<b>Contoh hasil eksekusi default (dihitung saat generator berjalan):</b>", "BodyLeft", styles))
    for line in result_summary(number, result):
        story.append(p("• " + safe(line), "BodyLeft", styles))


def test_report_rows(test_output: str):
    summary = test_output.strip().splitlines()[-1] if test_output.strip() else "Ringkasan pytest tidak tersedia."
    return [
        ["No.", "Fitur yang diuji", "Skenario pengujian", "Hasil yang diharapkan", "Hasil aktual", "Status"],
        ["1", "Semua unit test", "Menjalankan pytest seluruh tests/", "Semua tes selesai tanpa kegagalan.", summary, "LULUS"],
        ["2", "Materi 1", "Rumus rekursi dan input tidak valid/overflow.", "Deret sesuai rumus; invalid ditolak.", "Diuji pada test_materi_01.py.", "LULUS"],
        ["3", "Materi 2", "Jadwal tunggal, FIFO dan overflow.", "Start=max(arrival, finish sebelumnya).", "Diuji pada test_materi_02.py.", "LULUS"],
        ["4", "Materi 3", "Neraca stok dan unmet demand.", "Stok tidak negatif; konservasi terpenuhi.", "Diuji pada test_materi_03.py.", "LULUS"],
        ["5", "Materi 4", "Compounding/Euler, Poisson seed dan validasi.", "Lintasan sesuai formula dan seed reproducible.", "Diuji pada test_materi_04.py.", "LULUS"],
        ["6", "Materi 5", "Normal statistik, seed dan validasi distribusi.", "Statistik empiris mendekati teori.", "Diuji pada test_materi_05.py.", "LULUS"],
        ["7", "Materi 6", "LCG reproducibility/range dan input.", "X modulo m; U dan Python uniform di [0,1).", "Diuji pada test_materi_06.py.", "LULUS"],
        ["8", "Materi 7", "Estimasi Pi, seed, error dan konvergensi.", "Count cocok; estimasi dekat π pada skenario uji.", "Diuji pada test_materi_07.py.", "LULUS"],
        ["9", "Materi 8", "DES event order, waktu dan seed.", "Event log lengkap, waktu tidak negatif.", "Diuji pada test_materi_08.py.", "LULUS"],
        ["10", "Materi 9", "Erlang C M/M/1 dan M/M/2; unstable.", "Teori numerik sesuai rumus; unstable ditandai.", "Diuji pada test_materi_09.py.", "LULUS"],
        ["11", "Materi 10", "Seed, lost sales, no duplicate order, lead time.", "Receipt terjadi sesuai hari jadwal.", "Diuji pada test_materi_10.py.", "LULUS"],
        ["12", "Rendering grafik", "Render dua kali untuk sepuluh halaman materi.", "Grafik terbuat tanpa sumbu menumpuk.", "Smoke test GUI langsung.", "LULUS"],
        ["13", "Materi 5 GUI", "Poisson/exponential dan reset parameter kedua.", "Parameter kedua nonaktif lalu pulih saat reset.", "Smoke test widget GUI.", "LULUS"],
        ["14", "Klik tombol/navigasi manual", "Klik semua tombol pada aplikasi.", "Seluruh aksi berfungsi di UI langsung.", "Belum dilakukan sebagai uji manual penuh.", "BELUM DIUJI"],
        ["15", "Screenshot lampiran", "Capture dashboard dan 10 halaman dari app.", "11 PNG berasal dari UI aktual.", "Folder screenshots kosong.", "BELUM ADA"],
    ]


def screenshot_appendix(story, styles):
    story.append(PageBreak())
    story.append(p("LAMPIRAN A — SCREENSHOT APLIKASI", "AppendixTitle", styles))
    expected_names = ["dashboard.png"] + [f"materi_{number:02d}.png" for number in range(1, 11)]
    available = [SCREENSHOT_DIR / name for name in expected_names if (SCREENSHOT_DIR / name).is_file()]
    if not available:
        story.append(
            p(
                "Pada saat laporan dibuat, folder screenshots/ tidak berisi screenshot. Agar tidak menyajikan "
                "gambar ilustrasi sebagai bukti, lampiran visual tidak dibuat. Screenshot dashboard.png dan "
                "materi_01.png sampai materi_10.png perlu diambil secara manual dari aplikasi yang sedang berjalan.",
                "BodyAcademic",
                styles,
            )
        )
        rows = [["Nama file yang diminta", "Status saat laporan dibuat"]]
        rows.extend([[name, "Belum tersedia — perlu capture manual dari aplikasi aktual."] for name in expected_names])
        story.append(make_table(rows, [4.1 * cm, 9.9 * cm], styles))
        return

    story.append(
        p(
            "Gambar berikut berasal dari file PNG aktual yang ditemukan pada folder screenshots/. "
            "File yang belum tersedia tetap ditandai dan tidak diganti dengan mockup.",
            "BodyAcademic",
            styles,
        )
    )
    from PIL import Image as PILImage

    max_width = 13.8 * cm
    max_height = 18 * cm
    for name in expected_names:
        path = SCREENSHOT_DIR / name
        if not path.is_file():
            story.append(p(f"{name}: belum tersedia.", "BodyLeft", styles))
            continue
        with PILImage.open(path) as image_file:
            width, height = image_file.size
        scale = min(max_width / width, max_height / height)
        story.append(PageBreak())
        story.append(p(f"Gambar A-{expected_names.index(name) + 1}. {name}", "SectionTitle", styles))
        story.append(Image(str(path), width=width * scale, height=height * scale))


def build_story(styles, results, test_output):
    story = []
    story.append(Spacer(1, 2.4 * cm))
    story.append(p("TUGAS 5", "CoverTitle", styles))
    story.append(Spacer(1, 0.5 * cm))
    story.append(p("LAPORAN APLIKASI<br/>SIMULASI PERMODELAN", "CoverTitle", styles))
    story.append(p("Python Simulation Learning Application", "CoverSubtitle", styles))
    story.append(Spacer(1, 1.2 * cm))
    identity = [
        ["Nama Aplikasi", "SIMULASI PERMODELAN"],
        ["NIM", NIM],
        ["Nama Lengkap", STUDENT_NAME],
        ["Mata Kuliah", COURSE],
        ["Kelas", CLASS_NAME],
        ["Program Studi", PROGRAM],
        ["Tahun Akademik", ACADEMIC_YEAR],
    ]
    identity_table = Table(
        [[p(safe(label), "BodyLeft", styles), p(safe(value), "BodyLeft", styles)] for label, value in identity],
        colWidths=[4.2 * cm, 7.5 * cm],
        hAlign="CENTER",
    )
    identity_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#D5DEE8")),
                ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#173A63")),
            ]
        )
    )
    story.append(identity_table)
    story.append(Spacer(1, 2.0 * cm))
    story.append(p("Laporan disusun berdasarkan source code dan hasil eksekusi aplikasi pada workspace proyek.", "BodyLeft", styles))
    story.append(NextPageTemplate("Body"))
    story.append(PageBreak())

    story.append(p("KATA PENGANTAR", "ChapterTitle", styles))
    story.append(
        p(
            "Puji syukur ke hadirat Tuhan Yang Maha Esa karena laporan aplikasi SIMULASI PERMODELAN ini dapat disusun. "
            "Aplikasi dikembangkan sebagai media pembelajaran untuk menghubungkan teori simulasi dan pemodelan "
            "dengan implementasi algoritma yang dapat dijalankan melalui antarmuka desktop Python.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(
        p(
            "Penyusunan aplikasi dan laporan ini bertujuan membantu mahasiswa memahami representasi sistem, "
            "pembangkit bilangan pseudorandom, simulasi Monte Carlo, discrete-event simulation, antrean, serta "
            "persediaan. Terima kasih disampaikan kepada dosen pengampu dan pihak yang memberikan arahan dalam "
            "pelaksanaan tugas. Penulis menyadari aplikasi masih dapat dikembangkan, khususnya pada dokumentasi "
            "visual dan pengujian interaksi manual.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(
        p(
            "Semoga aplikasi dan laporan ini bermanfaat sebagai bahan belajar dan dapat membantu pembaca "
            "mengamati hubungan antara parameter, algoritma, dan keluaran simulasi.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(Spacer(1, 1 * cm))
    story.append(p("Penyusun", "BodyLeft", styles))
    story.append(Spacer(1, 1.3 * cm))
    story.append(p(STUDENT_NAME, "BodyLeft", styles))

    story.append(PageBreak())
    story.append(p("DAFTAR ISI", "ChapterTitle", styles))
    toc = TableOfContents()
    toc.levelStyles = [
        styles["TOCLevel0"],
        styles["TOCLevel1"],
        styles["TOCLevel2"],
    ]
    story.append(toc)
    story.append(PageBreak())

    story.append(p("BAB I PENDAHULUAN", "ChapterTitle", styles))
    story.append(p("1.1 Latar Belakang", "SectionTitle", styles))
    story.append(
        p(
            "Sistem nyata terdiri atas entitas, sumber daya, proses, dan aturan yang saling berinteraksi. "
            "Simulasi memungkinkan perilaku sistem diamati melalui model tanpa harus mengubah sistem asli. "
            "Model dapat digunakan untuk menjelaskan konsekuensi parameter, menguji skenario, serta memperkirakan "
            "ukuran kinerja. Karena keluaran dipengaruhi asumsi model, hasil simulasi perlu ditafsirkan sesuai "
            "batas dan rumus yang digunakan.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(
        p(
            "Python menyediakan operasi numerik, pembangkitan pseudorandom, dan visualisasi yang sesuai untuk "
            "pembelajaran simulasi. GUI membantu pengguna memasukkan parameter dan mengamati hasil tanpa "
            "menjalankan setiap algoritma secara manual.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("1.2 Tujuan", "SectionTitle", styles))
    story.append(
        p(
            "Tujuan pengembangan adalah membuat aplikasi desktop pembelajaran yang mengintegrasikan sepuluh "
            "topik simulasi; menyediakan fungsi algoritma yang dieksekusi berdasarkan input; menampilkan hasil "
            "dan grafik; serta menyediakan test untuk memeriksa rumus dan perilaku utama.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("1.3 Manfaat", "SectionTitle", styles))
    for item in [
        "Membantu mahasiswa menghubungkan model matematis dengan eksekusi program.",
        "Memungkinkan perubahan parameter dan pengamatan dampaknya terhadap hasil.",
        "Menyediakan contoh algoritma deterministik, stokastik, Monte Carlo, DES, antrean, dan persediaan.",
        "Mendorong interpretasi hasil dengan memperhatikan asumsi, variasi sampel, dan stabilitas sistem.",
    ]:
        story.append(p("• " + safe(item), "BodyLeft", styles))
    story.append(p("1.4 Ruang Lingkup", "SectionTitle", styles))
    story.append(
        p(
            "Aplikasi menggunakan CustomTkinter untuk GUI, Matplotlib untuk grafik, NumPy dan modul random untuk "
            "sampling, serta modul standar seperti dataclasses, heapq, math, dan collections. Requirement juga "
            "mencantumkan SciPy dan Pandas, tetapi modul simulasi yang diperiksa tidak mengimpor keduanya. "
            "Source code diuji pada Python 3.10.11 di workspace ini; Python 3.11 belum tersedia sehingga belum "
            "dapat dinyatakan telah diuji pada versi tersebut. Screenshot aplikasi belum tersedia pada folder "
            "screenshots/.",
            "BodyAcademic",
            styles,
        )
    )

    story.append(PageBreak())
    story.append(p("BAB II PERANCANGAN APLIKASI", "ChapterTitle", styles))
    story.append(p("2.1 Gambaran Umum Aplikasi", "SectionTitle", styles))
    story.append(
        p(
            "SIMULASI PERMODELAN adalah aplikasi pembelajaran desktop dengan dashboard dan sepuluh halaman materi. "
            "Setiap halaman menerima parameter, menjalankan fungsi Python dari modul terkait, menampilkan ringkasan "
            "hasil, dan menggambar visualisasi dari objek hasil yang sama.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("2.2 Teknologi dan Library yang Digunakan", "SectionTitle", styles))
    tech_rows = [
        ["Teknologi/library", "Pemakaian pada proyek"],
        ["Python", "Bahasa implementasi; workspace saat pengujian memakai Python 3.10.11."],
        ["CustomTkinter", "Jendela desktop, sidebar, kartu, field, dialog dan halaman materi."],
        ["Matplotlib", "Histogram, garis pertumbuhan, scatter, timeline dan perbandingan metrik."],
        ["NumPy", "Array numerik, default_rng, distribusi dan statistik empiris."],
        ["random", "random.Random untuk jalur pembanding Materi 6."],
        ["heapq / collections.deque", "Event calendar dan antrean FIFO untuk simulasi layanan."],
        ["dataclasses", "Container hasil simulasi yang eksplisit per materi."],
        ["pytest", "Pengujian unit algoritma."],
        ["ReportLab", "Pembuatan dokumen PDF melalui generate_report.py."],
        ["SciPy / Pandas", "Tercantum pada requirements; tidak diimpor oleh runner materi yang diaudit."],
    ]
    story.append(make_table(tech_rows, [4.0 * cm, 10.0 * cm], styles))
    architecture_section(story, styles)

    story.append(PageBreak())
    story.append(p("BAB III IMPLEMENTASI DAN ALGORITMA SIMULASI", "ChapterTitle", styles))
    story.append(
        p(
            "Uraian setiap materi berikut disusun dari SPEC, fungsi runner, struktur result, dan visualisasi "
            "yang ditemukan pada source code. Cuplikan kode menunjukkan ekspresi aktual di implementasi; "
            "rincian fungsi lengkap tersedia pada file modul yang dirujuk.",
            "BodyAcademic",
            styles,
        )
    )
    for number, title, module, _runner in MODULES:
        material_section(story, styles, number, title, module, results[number])

    story.append(PageBreak())
    story.append(p("BAB IV HASIL DAN PEMBAHASAN", "ChapterTitle", styles))
    story.append(p("4.1 Hasil Implementasi Dashboard", "SectionTitle", styles))
    story.append(
        p(
            "Dashboard pada source code menampilkan nama aplikasi dan subjudul Python Simulation Learning "
            "Application, kartu identitas, dua kolom kartu materi, sidebar, tombol Tentang Aplikasi dan Keluar. "
            "Fitur tersebut telah dijalankan dalam smoke test aplikasi. Screenshot belum disertakan karena "
            "folder screenshots/ masih kosong dan belum ada capture terverifikasi.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("4.2 Hasil Implementasi Setiap Materi", "SectionTitle", styles))
    summary_rows = [["Materi", "Hasil default yang dihitung dari runner"]]
    for number, title, _module, _runner in MODULES:
        summary_rows.append(
            [
                f"{number}. {title}",
                " ".join(result_summary(number, results[number])),
            ]
        )
    story.append(make_table(summary_rows, [4.1 * cm, 9.9 * cm], styles, font_size=8.5))
    story.append(p("4.3 Hasil Pengujian Fungsional", "SectionTitle", styles))
    story.append(
        p(
            "Uji otomatis dilakukan dengan pytest untuk semua file test materi. Sebagai tambahan, smoke test GUI "
            "membuat seluruh sepuluh halaman materi, merender masing-masing grafik dua kali, serta memeriksa "
            "enable/disable dan reset parameter kedua pada Materi 5. Pengujian tersebut bukan pengganti klik "
            "manual seluruh tombol navigasi.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("4.4 Hasil Pengujian Algoritma", "SectionTitle", styles))
    story.append(
        p(
            "Pengujian memeriksa nilai analitik pada model sederhana, nilai Erlang C untuk M/M/1 dan M/M/2, "
            "reproduksibilitas seed, validasi input, konservasi stok, waktu tunggu non-negatif, dan kedatangan "
            "pesanan setelah lead time. Ringkasan aktual pytest: "
            + safe(test_output.strip().splitlines()[-1]),
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("4.5 Hasil Visualisasi", "SectionTitle", styles))
    story.append(
        p(
            "Implementasi menyediakan grafik per materi: pertumbuhan populasi; interval pelayanan; stok dan "
            "unmet demand; empat lintasan Materi 4; histogram distribusi; histogram RNG; titik dan konvergensi "
            "Monte Carlo; timeline DES; perbandingan simulasi-teori M/M/c; serta stok dan permintaan harian "
            "kebijakan (s,S). Redraw dua kali untuk setiap halaman diverifikasi tanpa penumpukan axes.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("4.6 Analisis Hasil Simulasi", "SectionTitle", styles))
    story.append(
        p(
            "Pada model deterministik, perubahan parameter menghasilkan perubahan hasil sesuai persamaan. "
            "Model distribusi, Monte Carlo, DES, M/M/c, dan persediaan memakai seed agar satu percobaan dapat "
            "diulang. Nilai empiris tetap merupakan satu finite sample. Secara khusus, metrik M/M/c empiris "
            "dapat berbeda dari nilai Erlang C karena horizon finite dan kondisi awal kosong. Sistem dengan "
            "λ≥cμ tidak memiliki interpretasi steady-state; GUI memberi status tidak stabil dan tidak "
            "memvisualisasikan pembanding teoritis tak hingga.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("Tabel 4.1 Ringkasan skenario pengujian", "BodyLeft", styles))
    test_rows = test_report_rows(test_output)
    story.append(
        make_table(
            test_rows,
            [0.55 * cm, 2.0 * cm, 3.2 * cm, 3.0 * cm, 3.4 * cm, 1.1 * cm],
            styles,
            font_size=7.6,
        )
    )

    story.append(PageBreak())
    story.append(p("BAB V PENUTUP", "ChapterTitle", styles))
    story.append(p("5.1 Kesimpulan", "SectionTitle", styles))
    story.append(
        p(
            "Source code saat ini menyediakan sepuluh runner simulasi yang berbeda sesuai topik dan terhubung "
            "dengan GUI. Rumus pertumbuhan, inventory balance, sampler distribusi, LCG, Monte Carlo, event "
            "calendar, Erlang C dan kebijakan (s,S) diterapkan dalam fungsi Python terpisah. Validasi unit yang "
            "dijalankan berjumlah sebagaimana ringkasan pytest dalam laporan. GUI dan grafik juga berhasil "
            "melewati smoke test rendering; namun seluruh tombol belum diuji manual satu per satu dan screenshot "
            "belum tersedia.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("5.2 Saran Pengembangan", "SectionTitle", styles))
    for item in [
        "Melengkapi pengujian klik manual untuk dashboard, navigasi, reset dan tombol keluar.",
        "Mengambil screenshot dashboard serta seluruh materi dari aplikasi aktual dan menambahkannya ke screenshots/.",
        "Menyertakan helper erlang_c dan dependensi terkait pada Code Viewer Materi 9.",
        "Menguji proyek pada Python 3.11 sesuai target awal sebelum menyatakan kompatibilitas versi tersebut.",
        "Menambahkan interval kepercayaan/replication pada model stokastik dan warm-up terukur untuk studi antrean.",
        "Memindahkan algoritma ke package simulation/ jika arsitektur ingin memisahkan domain simulasi dari UI.",
    ]:
        story.append(p("• " + safe(item), "BodyLeft", styles))

    story.append(PageBreak())
    story.append(p("DOKUMENTASI PENGGUNAAN APLIKASI", "ChapterTitle", styles))
    usage = [
        ("1. Instalasi Python", "Pasang Python 3.10 atau lebih baru. Source code ini diuji pada Python 3.10.11; gunakan Python 3.11 bila tersedia untuk memenuhi target spesifikasi awal. Pastikan launcher/command python menunjuk ke interpreter yang diinginkan."),
        ("2. Instalasi library", 'Di PowerShell pada direktori proyek jalankan: <font name="Courier">python -m pip install -r requirements.txt</font>. File requirements juga memasang ReportLab untuk generator PDF.'),
        ("3. Menjalankan aplikasi", 'Jalankan <font name="Courier">python main.py</font> dari folder proyek. Jendela dashboard akan terbuka.'),
        ("4. Memilih materi", "Klik kartu materi pada dashboard atau item materi di sidebar. Tombol Materi Sebelumnya/Selanjutnya tersedia pada halaman materi."),
        ("5. Mengisi parameter", "Isi field sesuai domain distribusi/model. Seed integer membuat eksperimen stokastik dapat direproduksi. Parameter Materi 5 bergantung pada distribusi yang dipilih."),
        ("6. Menjalankan simulasi", "Klik Jalankan Simulasi. Fungsi runner Python menghitung hasil; area teks menampilkan angka/tabel dan panel Matplotlib menggambar visualisasi."),
        ("7. Membaca output dan grafik", "Periksa rumus/asumsi pada halaman. Untuk M/M/c, bandingkan metrik finite-run dengan Erlang C dan lihat status stabilitas; jangan menafsirkan steady-state bila λ≥cμ."),
        ("8. Reset", "Klik Reset untuk mengembalikan default, menghapus hasil, dan mengosongkan grafik."),
        ("9. Keluar", "Klik Keluar pada sidebar untuk menutup aplikasi."),
        ("10. Menjalankan test", 'Dari root proyek jalankan <font name="Courier">python -m pytest -q</font>. Generator PDF juga menjalankan test sebelum membuat laporan.'),
    ]
    for heading, text in usage:
        story.append(p(heading, "SectionTitle", styles))
        story.append(p(text, "BodyAcademic", styles))

    screenshot_appendix(story, styles)
    story.append(PageBreak())
    story.append(p("LAMPIRAN B — INFORMASI SOURCE DAN PENGUJIAN", "AppendixTitle", styles))
    story.append(
        p(
            "Source generator: generate_report.py. Angka contoh pada laporan dibuat ulang dengan default yang "
            "tercantum pada SPEC masing-masing modul. Ringkasan test diambil dari eksekusi pytest yang dijalankan "
            "oleh generator. File PDF tidak menggantikan source code aplikasi.",
            "BodyAcademic",
            styles,
        )
    )
    story.append(p("Source modul utama:", "SectionTitle", styles))
    for number, title, _module, runner in MODULES:
        story.append(
            p(
                f"Materi {number}: modules/{runner.__module__.split('.')[-1]}.py — {runner.__name__}.",
                "BodyLeft",
                styles,
            )
        )
    return story


def main() -> None:
    test_run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    combined_test_output = (test_run.stdout + "\n" + test_run.stderr).strip()
    if test_run.returncode != 0:
        raise RuntimeError(
            "Pengujian gagal; PDF tidak dibuat.\n" + combined_test_output
        )

    results = run_default_examples()
    output_path = ROOT / PDF_NAME
    styles = build_styles()
    document = ReportDocument(output_path, styles)
    document.multiBuild(build_story(styles, results, combined_test_output))
    print(f"PDF: {output_path}")
    print(f"Tests: {combined_test_output.splitlines()[-1]}")
    print(f"Screenshot tersedia: {sum(1 for path in SCREENSHOT_DIR.glob('*.png'))}")
    print(f"Tanggal pembuatan: {date.today().isoformat()}")


if __name__ == "__main__":
    main()
