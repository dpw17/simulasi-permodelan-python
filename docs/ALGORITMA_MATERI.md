# Rumus, Model, dan Pseudocode Materi 1–10

Dokumen ini merangkum model yang dijalankan oleh fungsi runner pada `modules/materi_01.py` sampai
`modules/materi_10.py`. Parameter simulasi dibaca dari halaman materi. Untuk materi stokastik,
seed digunakan agar rangkaian pseudorandom dapat direproduksi. Rumus di bawah mengikuti urutan dan
asumsi aktual implementasi; penyederhanaan model dicatat pada tiap materi.

## Materi 1 — Konsep Dasar Simulasi dan Pemodelan

### Tujuan dan model
Memahami simulasi sebagai representasi sistem nyata melalui model pertumbuhan populasi diskrit.
Populasi berkembang dengan laju pertumbuhan tetap pada setiap periode. Model ini deterministik.

### Rumus

```text
P(t+1) = P(t) × (1 + r)
P(t)   = P(0) × (1 + r)^t
```

`P(t)` adalah populasi pada periode `t`, `P(0)` adalah populasi awal, `r` adalah laju pertumbuhan
per periode, dan `t` adalah indeks periode.

### Pseudocode aktual

```text
validasi P0 >= 0, r > -1, T bilangan bulat dan T >= 0
values = [P0]
ulangi T kali:
    values tambahkan values terakhir × (1 + r)
    jika nilai terakhir tidak finite: hentikan dengan kesalahan
kembalikan periode 0..T, seluruh values, dan values[T]
```

### Input, output, dan interpretasi
Input: populasi awal, laju pertumbuhan, jumlah periode. Output: tabel populasi dari periode 0 hingga
periode akhir, nilai akhir, dan grafik. Nilai populasi tidak dibulatkan ke bilangan bulat. Seed tidak
digunakan karena algoritma ini deterministik.

Implementasi: `simulate_population` pada `modules/materi_01.py`.

## Materi 2 — Konsep Sistem dan Identifikasi Masalah

### Tujuan dan model
Memetakan input-proses-output pada layanan satu petugas. Entitas adalah pelanggan; input berupa waktu
kedatangan, proses berupa pelayanan, dan output berupa pelanggan yang selesai. Kedatangan berjarak
tetap dan waktu pelayanan konstan; modul ini bukan model stokastik.

### Rumus

```text
A_i = (i - 1) × interval_kedatangan
S_i = max(A_i, C_(i-1))       dengan C_0 = 0
C_i = S_i + s
W_i = S_i - A_i
```

`A_i` adalah waktu kedatangan pelanggan ke-i, `S_i` waktu mulai pelayanan, `C_i` waktu selesai,
`s` durasi pelayanan, dan `W_i` waktu tunggu.

### Pseudocode aktual

```text
validasi jumlah pelanggan >= 1, interval >= 0, pelayanan > 0
buat waktu kedatangan i × interval untuk i=0..jumlah-1
untuk setiap indeks i:
    selesai_sebelumnya = finish[i-1], atau 0 untuk i pertama
    start[i] = max(arrival[i], selesai_sebelumnya)
    finish[i] = start[i] + waktu_pelayanan
kembalikan jadwal, waktu proses, dan jumlah selesai
```

### Input, output, dan interpretasi
Input: jumlah pelanggan, interval kedatangan, waktu pelayanan. Output: waktu kedatangan, mulai dan
selesai per pelanggan, waktu pelayanan, pelanggan selesai, total waktu proses, serta grafik interval
pelayanan. Jika interval lebih pendek daripada waktu pelayanan, pelanggan menunggu server tersedia.
Overflow waktu jadwal ditolak.

Implementasi: `simulate_service` pada `modules/materi_02.py`.

## Materi 3 — Pemodelan Sistem

### Tujuan dan model
Menerapkan neraca stok sederhana. Pada setiap periode, barang masuk ditambahkan lebih dahulu,
kemudian permintaan dipenuhi sebanyak stok yang tersedia. Permintaan yang tidak dapat dipenuhi
dicatat sebagai unmet demand dan tidak menjadi backorder.

### Rumus

```text
Available_t = Stock_(t-1) + Incoming_t
Unmet_t     = max(Demand_t - Available_t, 0)
Stock_t     = max(Available_t - Demand_t, 0)
```

`Stock_(t-1)` adalah stok yang dibawa dari periode sebelumnya, `Incoming_t` barang masuk,
`Demand_t` permintaan, `Available_t` stok sebelum pemenuhan, `Unmet_t` permintaan tidak terpenuhi,
dan `Stock_t` stok akhir.

### Pseudocode aktual

```text
validasi stok awal, barang masuk, permintaan >= 0 dan periode >= 1
stock = stok_awal
untuk setiap periode:
    available = stock + barang_masuk
    unmet = max(permintaan - available, 0)
    stock = max(available - permintaan, 0)
    simpan available, unmet, stock
hitung total barang masuk dan total permintaan
kembalikan seluruh deret dan stok akhir
```

### Input, output, dan interpretasi
Input: stok awal, barang masuk konstan per periode, permintaan konstan per periode, jumlah periode.
Output: tabel stok/masuk/permintaan/unmet per periode, total masuk, total permintaan, stok akhir,
serta grafik stok. Identitas neraca untuk seluruh periode adalah:

```text
stok_akhir = stok_awal + total_barang_masuk - (total_permintaan - total_unmet)
```

Implementasi: `simulate_inventory` pada `modules/materi_03.py`.

## Materi 4 — Klasifikasi dan Metode Simulasi

### Tujuan dan model
Memperbandingkan empat lintasan: diskrit deterministik, diskrit stokastik berbasis kedatangan
Poisson, kontinu deterministik Euler, dan kontinu stokastik geometric Brownian motion (GBM).
Laju `r` disyaratkan non-negatif agar dapat menjadi laju Poisson.

### Rumus

```text
dt = durasi / jumlah_langkah

Diskrit deterministik (compounding):
P[k+1] = P[k] × (1 + r)^dt

Diskrit stokastik (akumulasi kedatangan):
N[k+1] = N[k] + K[k],   K[k] ~ Poisson(r × dt)

Kontinu deterministik (Euler untuk dP/dt = rP):
P[k+1] = P[k] + rP[k]dt = P[k](1 + rdt)

GBM:
P[k+1] = P[k] × exp((r - σ²/2)dt + σ√dt Z[k]),   Z[k] ~ N(0,1)
```

`P[k]` adalah nilai lintasan, `N[k]` akumulasi hitungan kedatangan, `r` laju pertumbuhan/kedatangan,
`dt` ukuran langkah, `σ` volatilitas, dan `Z[k]` variabel normal baku. Lintasan Poisson merupakan
proses kedatangan aditif, bukan pertumbuhan yang proporsional terhadap populasi.

### Pseudocode aktual

```text
validasi nilai awal > 0, laju >= 0, durasi > 0, langkah integer >= 1,
         volatilitas >= 0, dan seed integer
buat Generator(seed); dt = durasi / langkah
untuk langkah:
    diskrit_deterministik *= (1 + r)^dt
buat K[0..langkah-1] dari Poisson(r × dt)
akumulasikan K mulai dari nilai_awal
untuk langkah:
    Euler[k+1] = Euler[k] × (1 + rdt)
    GBM[k+1] = GBM[k] × exp((r - σ²/2)dt + σ√dt Z[k])
tolak lintasan non-finite atau hasil GBM yang underflow
kembalikan empat lintasan dan vektor waktu
```

### Input, output, dan interpretasi
Input: nilai awal, laju pertumbuhan/laju Poisson, durasi, langkah, volatilitas, seed. Output: empat
lintasan dan grafik perbandingan. Seed yang sama mereproduksi komponen Poisson dan GBM. Compounding
diskrit dan pendekatan Euler merupakan metode numerik berbeda, sehingga hasil lintasannya dapat
berbeda.

Implementasi: `simulate_comparison` pada `modules/materi_04.py`.

## Materi 5 — Probabilitas dan Distribusi Probabilitas

### Tujuan dan model
Mengambil sampel dari Uniform, Normal, Binomial, Poisson, atau Eksponensial, kemudian membandingkan
statistik empiris dengan nilai teoretis. Sampling menggunakan `numpy.random.default_rng(seed)`.

### Rumus statistik

Untuk sampel `x_1,...,x_n`, implementasi menghitung:

```text
mean_empiris = (Σ x_i) / n
variance_empiris = (Σ (x_i - mean_empiris)²) / n      # ddof=0
std_empiris = √variance_empiris
```

Momen teoretis distribusi:

| Distribusi | Parameter | Mean | Variance |
|---|---|---:|---:|
| Uniform(a,b) | `b > a` | `(a+b)/2` | `(b-a)²/12` |
| Normal(μ,σ) | `σ >= 0` | `μ` | `σ²` |
| Binomial(n,p) | `n` integer non-negatif, `0 <= p <= 1` | `np` | `np(1-p)` |
| Poisson(λ) | `λ >= 0` | `λ` | `λ` |
| Eksponensial(scale=β) | `β > 0` | `β` | `β²` |

### Pseudocode aktual

```text
validasi jumlah sampel >= 1, seed integer, dan parameter finite
buat rng = default_rng(seed)
pilih sampler sesuai nama distribusi dan validasi parameternya
samples = sampler(parameter, jumlah_sampel)
hitung mean, variance (ddof=0), dan standard deviation empiris
hitung mean/variance/std teoritis
kembalikan sampel dan statistik
```

### Input, output, dan interpretasi
Input: nama distribusi, jumlah sampel, dua parameter generik, seed. Parameter pertama/kedua
ditafsirkan sesuai distribusi: batas Uniform, mean/std Normal, n/p Binomial, λ Poisson, atau scale
Eksponensial. GUI menonaktifkan parameter kedua untuk Poisson dan Eksponensial. Output: histogram,
mean, variance, standard deviation empiris dan teoretis. Perbedaan empiris-teoretis wajar akibat
sampling; ini bukan jaminan bahwa setiap sampel lebih dekat ketika ukuran sampel bertambah.

Implementasi: `sample_distribution` pada `modules/materi_05.py`.

## Materi 6 — Bilangan Acak dan Random Number Generation

### Tujuan dan model
Membandingkan LCG dengan Python `random.Random`. Keduanya adalah pseudorandom generator, bukan
sumber bilangan acak sejati.

### Rumus

```text
X_(n+1) = (aX_n + c) mod m
U_n     = X_n / m
```

`X_n` adalah state integer, `a` multiplier, `c` increment, `m` modulus, dan `U_n` bilangan pada
rentang `[0,1)`.

### Pseudocode aktual

```text
validasi m integer positif dalam kapasitas int64
validasi seed integer pada 0..m-1, a,c integer non-negatif, count >= 1
X = seed
ulang count kali:
    X = (a × X + c) mod m
    simpan X dan X/m
buat count nilai dari random.Random(seed).random()
kembalikan kedua urutan dan statistiknya
```

### Input, output, dan interpretasi
Input: seed, multiplier, increment, modulus, jumlah bilangan. Output: state dan bilangan uniform
LCG, nilai uniform Python RNG, histogram kedua seri, minimum/maksimum, mean, dan variance.
Reproduksibilitas berasal dari seed; kualitas/periode LCG dipengaruhi pemilihan `a`, `c`, dan `m`.

Implementasi: `generate_random_numbers` pada `modules/materi_06.py`.

## Materi 7 — Simulasi Monte Carlo

### Tujuan dan model
Mengestimasi nilai π dengan sampling titik uniform dalam persegi `[-1,1] × [-1,1]`. Rasio luas
lingkaran satuan terhadap persegi adalah π/4.

### Rumus

```text
inside_i = 1 jika x_i² + y_i² <= 1, selain itu 0
π_hat = 4 × (Σ inside_i) / n
error_absolut = |π_hat - π|
π_hat_k = 4 × (Σ_(i=1..k) inside_i) / k
```

`n` adalah jumlah sampel; `k` indeks prefiks sampel untuk kurva konvergensi.

### Pseudocode aktual

```text
validasi sample_count integer >= 1 dan seed integer
buat rng = default_rng(seed)
x = uniform(-1,1,n); y = uniform(-1,1,n)
inside = (x*x + y*y <= 1)
inside_count = jumlah nilai True
estimate = 4 × inside_count / n
hitung cumulative sum(inside) dan estimate untuk setiap prefiks 1..n
kembalikan koordinat, klasifikasi, estimasi, error, dan konvergensi
```

### Input, output, dan interpretasi
Input: jumlah sampel dan seed. Output: total titik, titik di dalam/luar, estimasi π, error absolut,
scatter plot dan grafik konvergensi. Penambahan sampel memperbaiki akurasi secara statistik, tetapi
error tidak wajib turun monoton pada setiap percobaan.

Implementasi: `estimate_pi` pada `modules/materi_07.py`.

## Materi 8 — Discrete Event Simulation (DES)

### Tujuan dan model
Mensimulasikan layanan satu server menggunakan event calendar `heapq`, simulation clock implisit
berupa timestamp event terpopuler, kedatangan dan keberangkatan. Waktu antar-kedatangan dan
pelayanan disampling secara eksponensial dengan mean yang menjadi input. Pelanggan menunggu FIFO.

### Rumus

```text
arrival_i = Σ_(j=1..i) Exponential(mean_interarrival)
service_i ~ Exponential(mean_service)
start_i = max(arrival_i, departure_server_sebelumnya)
wait_i = start_i - arrival_i
finish_i = start_i + service_i
```

### Pseudocode aktual

```text
validasi jumlah pelanggan >= 1, mean interarrival/service > 0, seed integer
buat arrival kumulatif eksponensial; push setiap (waktu, ARRIVAL, pelanggan) ke heap
server_busy = False; queue = []
selama heap tidak kosong:
    (waktu, jenis, pelanggan) = pop timestamp terkecil
    jika ARRIVAL:
        simpan waktu kedatangan
        jika server kosong: mulai service, sample service, push DEPARTURE
        jika server sibuk: append pelanggan ke queue FIFO
    jika DEPARTURE:
        jika queue tidak kosong: pop pelanggan pertama, mulai service, push DEPARTURE
        jika tidak: tandai server kosong
wait = start - arrival; total_time = maksimum waktu selesai
```

### Input, output, dan interpretasi
Input: jumlah pelanggan, mean antar-kedatangan, mean pelayanan, seed. Output: event log yang
diambil berdasarkan waktu, arrival/start/finish/wait per pelanggan, total waktu, dan timeline
menunggu/melayani. Random seed membuat urutan sampling dapat diulang. Perilaku antrean berubah
menurut variasi waktu sampel dan rasio beban layanan.

Implementasi: `simulate_des` pada `modules/materi_08.py`.

## Materi 9 — Pemodelan Sistem Antrean (M/M/c)

### Tujuan dan model
Menyimulasikan antrean FIFO dengan kedatangan Poisson (waktu antar-kedatangan eksponensial),
waktu pelayanan eksponensial independen, `c` server paralel, dan kapasitas antrean tidak terbatas.
Event calendar memakai heap, antrean memakai `collections.deque`.

### Rumus teori Erlang C

```text
a = λ/μ
ρ = λ/(cμ)
P0 = 1 / [Σ_(k=0..c-1) a^k/k! + (a^c/c!) × cμ/(cμ-λ)]
C  = (a^c/c!) × cμ/(cμ-λ) × P0
Lq = C × λ/(cμ-λ)
Wq = Lq/λ
W  = Wq + 1/μ
L  = λW
```

`λ` adalah arrival rate, `μ` service rate per server, `c` jumlah server, `C` probabilitas pelanggan
harus menunggu, `Wq` waktu tunggu rata-rata, `W` waktu dalam sistem, `Lq` panjang antrean, dan `L`
jumlah dalam sistem. Syarat stabilitas adalah `λ < cμ`. Jika tidak stabil, implementasi
mengembalikan nilai teoritis tak hingga.

### Rumus metrik empiris

```text
Lq_sim = integral Q(t) dt / T
L_sim  = integral [Q(t) + B(t)] dt / T
utilisasi_sim = integral B(t) dt / (cT)
Wq_sim = mean(start_i - arrival_i)
W_sim  = mean(finish_i - arrival_i)
```

`Q(t)` jumlah yang menunggu, `B(t)` jumlah server sibuk, dan `T` adalah horizon dari waktu 0 sampai
keberangkatan terakhir.

### Pseudocode aktual

```text
validasi jumlah pelanggan >= 1, lambda/mu > 0, c >= 1, seed integer
jadwalkan arrival kumulatif Exponential(1/lambda) pada event heap
queue = deque(); busy = 0; area_queue = area_system = area_busy = 0
untuk event berdasarkan timestamp:
    akumulasikan count saat ini × elapsed time ke setiap area
    jika arrival dan busy < c: mulai service Exponential(1/mu), push departure
    jika arrival dan semua server busy: append ke queue
    jika departure: busy--; bila queue ada, popleft dan mulai service server
hitung mean waktu pelanggan dan area/T
hitung Erlang C jika stabil; jika tidak, nilai teori tak hingga
kembalikan metrik simulasi, teori, dan status stabilitas
```

### Input, output, dan interpretasi
Input: jumlah pelanggan, arrival rate λ, service rate μ per server, c, seed. Output: Wq, W, Lq, L,
utilisasi, jumlah selesai, metrik teori Erlang C, dan grafik perbandingan. Hasil simulasi adalah
finite-run dan dapat berbeda dari teori steady-state karena variasi sampel dan kondisi awal.
Implementasi memberi status tidak stabil untuk `λ >= cμ`; nilai teori tidak divisualisasikan sebagai
pembanding finite.

Implementasi: `simulate_mm_c` dan `erlang_c` pada `modules/materi_09.py`.

## Materi 10 — Implementasi Model Simulasi Persediaan (s, S)

### Tujuan dan model
Menggabungkan permintaan harian Poisson, stok, pipeline pesanan, reorder point `s`, order-up-to
level `S`, dan lead time integer. Sistem memakai lost sales: permintaan yang tidak dapat dipenuhi
dicatat sebagai unmet dan tidak menjadi backorder.

### Rumus

```text
Demand_t ~ Poisson(mean_demand)
Fulfilled_t = min(Stock_available_t, Demand_t)
Unmet_t = Demand_t - Fulfilled_t
Stock_after_demand_t = Stock_available_t - Fulfilled_t
InventoryPosition_t = Stock_after_demand_t + Σ outstanding_orders

jika InventoryPosition_t <= s:
    Q_t = S - InventoryPosition_t
    jadwalkan receipt pada indeks hari t + lead_time
```

`s` adalah reorder point, `S` order-up-to level, `Q_t` jumlah pesanan, dan outstanding orders
adalah seluruh kuantitas yang masih dalam perjalanan.

### Pseudocode aktual

```text
validasi stok/s/S/mean demand finite non-negatif, S >= s,
         lead_time integer >= 1, hari integer >= 1, seed integer
stock = initial_stock; pending_orders = {}
untuk day=0..days-1:
    stock += pending_orders.pop(day, 0)       # receipt di awal hari
    demand = Poisson(mean_demand)
    fulfilled = min(stock, demand)
    unmet = demand - fulfilled
    stock -= fulfilled
    pending = jumlah seluruh pending_orders
    position = stock + pending
    jika position <= s:
        Q = S - position
        jika Q > 0: jadwalkan Q pada day + lead_time
    simpan demand, receipt, Q, stock, unmet
kembalikan deret harian dan agregat
```

### Input, output, dan interpretasi
Input: stok awal, `s`, `S`, rata-rata permintaan harian, lead time, hari simulasi, seed. Output:
tabel stok/demand/receipt/order/unmet, stok akhir, total permintaan, total unmet demand, jumlah
pemesanan, dan grafik stok serta demand. Posisi persediaan memasukkan pesanan dalam perjalanan
sehingga tidak melakukan pemesanan berulang untuk kuantitas yang sudah dipesan. Pesanan yang
jadwal kedatangannya berada di luar horizon belum masuk ke stok yang dilaporkan.

Implementasi: `simulate_reorder_inventory` pada `modules/materi_10.py`.

## Ringkasan penggunaan seed

| Materi | Stokastik? | Penggunaan seed |
|---|---|---|
| 1 | Tidak | Tidak digunakan; pertumbuhan deterministik. |
| 2 | Tidak | Tidak digunakan; kedatangan berjarak tetap dan waktu layanan konstan. |
| 3 | Tidak | Tidak digunakan; barang masuk dan permintaan konstan. |
| 4 | Ya, pada Poisson dan GBM | Seed untuk satu `numpy.random.default_rng`. |
| 5 | Ya | Seed untuk sampling distribusi NumPy yang dipilih. |
| 6 | Pseudorandom | Seed LCG dan `random.Random`. |
| 7 | Ya | Seed untuk koordinat Monte Carlo. |
| 8 | Ya | Seed untuk antar-kedatangan dan waktu pelayanan eksponensial. |
| 9 | Ya | Seed untuk antar-kedatangan dan waktu pelayanan eksponensial. |
| 10 | Ya | Seed untuk demand Poisson harian. |
