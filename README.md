# SIMULASI PERMODELAN

**Python Simulation Learning Application** adalah aplikasi desktop pembelajaran Simulasi dan
Pemodelan. Aplikasi menyediakan dashboard dan sepuluh materi dengan parameter yang dapat diubah,
fungsi simulasi Python, tabel/teks hasil, serta visualisasi Matplotlib.

## Identitas Mahasiswa

- **NIM:** `[ISI NIM]`
- **Nama:** `[ISI NAMA LENGKAP]`
- **Mata kuliah:** Simulasi Permodelan
- **Kelas:** R.02
- **Program studi:** Informatika

## Fitur

- Dashboard dark mode dengan sidebar, kartu sepuluh materi, identitas, Tentang Aplikasi, dan Keluar.
- Halaman materi menampilkan tujuan, teori, rumus, input, Code Viewer, hasil, grafik, Reset, dan navigasi.
- Fungsi simulasi terpisah pada `modules/materi_01.py` sampai `modules/materi_10.py`.
- Seed tersedia pada simulasi stokastik untuk eksperimen yang dapat direproduksi.
- Validasi parameter menolak nilai yang tidak sesuai dengan domain model.
- Code Viewer menampilkan source fungsi runner yang digunakan halaman. Pada Materi 9, helper
  `erlang_c` dipanggil oleh runner tetapi tidak ikut ditampilkan pada Code Viewer.

## Materi

| No. | Materi | Metode utama |
|---:|---|---|
| 1 | Konsep Dasar Simulasi dan Pemodelan | Pertumbuhan eksponensial diskrit |
| 2 | Konsep Sistem dan Identifikasi Masalah | Layanan deterministik satu server |
| 3 | Pemodelan Sistem | Neraca stok dan unmet demand |
| 4 | Klasifikasi dan Metode Simulasi | Diskrit compounding, kedatangan Poisson, Euler, dan GBM |
| 5 | Probabilitas dan Distribusi Probabilitas | Uniform, Normal, Binomial, Poisson, Eksponensial |
| 6 | Bilangan Acak dan Random Number Generation | LCG dan Python `random.Random` |
| 7 | Simulasi Monte Carlo | Estimasi pi dan konvergensi |
| 8 | Discrete Event Simulation | Event calendar `heapq` dan antrean FIFO |
| 9 | Pemodelan Sistem Antrean | M/M/c, metrik berbasis waktu, dan Erlang C |
| 10 | Implementasi Model Simulasi | Kebijakan persediaan (s, S) dengan lead time |

Rumus, asumsi, variabel, pseudocode, input, dan output tiap materi dijelaskan pada
[docs/ALGORITMA_MATERI.md](docs/ALGORITMA_MATERI.md).

## Teknologi

- Python (aplikasi ini telah dijalankan pada Python 3.10.11 di workspace).
- CustomTkinter untuk GUI.
- Matplotlib untuk grafik.
- NumPy dan modul standar `random`, `heapq`, `collections`, `math`, dan `dataclasses` untuk
  algoritma simulasi.
- pytest untuk pengujian.
- ReportLab untuk generator laporan PDF.

SciPy dan Pandas tercantum di `requirements.txt`, tetapi tidak diimpor oleh runner materi saat ini.
Python 3.11 merupakan target awal proyek, namun versi tersebut belum tersedia di workspace untuk
pengujian. Karena itu kompatibilitas Python 3.11 belum diklaim terverifikasi.

## Struktur Proyek

```text
SIMULASI_PEMODELAN/
├── main.py
├── requirements.txt
├── generate_report.py
├── app/
│   ├── dashboard.py
│   ├── materi_page.py
│   ├── navigation.py
│   ├── theme.py
│   └── widgets.py
├── modules/
│   ├── materi_01.py
│   ├── materi_02.py
│   ├── ...
│   └── materi_10.py
├── simulation/
│   └── __init__.py
├── docs/
│   └── ALGORITMA_MATERI.md
├── tests/
│   ├── test_materi_01.py
│   ├── ...
│   └── test_materi_10.py
└── screenshots/
```

Algoritma saat ini berada di `modules/`; folder `simulation/` belum berisi implementasi simulasi
selain `__init__.py`.

## Instalasi

Gunakan Python 3.10 atau yang lebih baru. Untuk memenuhi spesifikasi awal tugas, Python 3.11 dapat
digunakan setelah diuji pada lingkungan tersebut.

```powershell
cd "C:\UNAS\TUGAS 7\SIMULASI\SIMULASI_PEMODELAN"
python -m pip install -r requirements.txt
```

## Menjalankan Aplikasi

```powershell
python main.py
```

Pilih materi dari kartu dashboard atau sidebar. Isi parameternya, tekan **Jalankan Simulasi**, lalu
baca hasil dan grafik. **Reset** mengembalikan default dan menghapus hasil saat ini. **Kembali**
membuka dashboard; tombol materi sebelumnya/berikutnya berpindah halaman. **Keluar** menutup aplikasi.

## Pengujian

Jalankan seluruh unit test dari root proyek:

```powershell
python -m pytest -q
```

Pada pengujian terakhir yang dijalankan generator laporan, hasilnya **70 passed**. Pengujian tersebut
mencakup fungsi simulasi, kasus validasi, reproduksibilitas seed, rumus Erlang C, neraca stok, dan
lead time. Smoke test GUI juga merender ulang grafik sepuluh halaman dan memeriksa parameter kedua
Materi 5 serta Reset. Klik manual seluruh tombol navigasi belum dilakukan sebagai uji penuh.

## Laporan dan Screenshot

`generate_report.py` membuat laporan PDF menggunakan ReportLab dan menjalankan pytest terlebih dahulu.
PDF yang dihasilkan menggunakan nama
`Tugas_5_NIM_Nama_Lengkap_Simulasi_Permodelan_R.02.pdf`.
Sebelum dikumpulkan, PDF tersebut masih perlu pemeriksaan/perbaikan tipografi dan lampiran visual.

Folder `screenshots/` belum berisi screenshot aktual dashboard dan materi. Jangan menganggap screenshot
tersedia; ambil secara manual dari aplikasi yang berjalan sebelum melengkapi lampiran laporan.

