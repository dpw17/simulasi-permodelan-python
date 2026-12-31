from dataclasses import dataclass
import heapq
import math
import numpy as np


@dataclass(frozen=True)
class DesResult:
    event_log: list
    arrival_times: np.ndarray
    start_times: np.ndarray
    finish_times: np.ndarray
    waits: np.ndarray
    total_time: float


def simulate_des(customer_count: int, mean_interarrival: float, mean_service: float, seed: int) -> DesResult:
    if not isinstance(customer_count, (int, np.integer)) or isinstance(customer_count, bool) or customer_count < 1:
        raise ValueError("Jumlah pelanggan harus bilangan bulat positif.")
    if not math.isfinite(mean_interarrival) or mean_interarrival <= 0:
        raise ValueError("Rata-rata antar kedatangan harus positif.")
    if not math.isfinite(mean_service) or mean_service <= 0:
        raise ValueError("Rata-rata pelayanan harus positif.")
    if not isinstance(seed, (int, np.integer)):
        raise ValueError("Random seed harus bilangan bulat.")

    rng = np.random.default_rng(seed)
    events = []
    clock = 0.0
    for customer in range(customer_count):
        if customer == 0:
            clock = float(rng.exponential(mean_interarrival))
        else:
            clock += float(rng.exponential(mean_interarrival))
        heapq.heappush(events, (clock, 0, customer))

    queue = []
    server_busy = False
    arrivals = np.empty(customer_count, dtype=float)
    starts = np.empty(customer_count, dtype=float)
    finishes = np.empty(customer_count, dtype=float)
    log = []

    while events:
        time, kind, customer = heapq.heappop(events)
        if kind == 0:
            arrivals[customer] = time
            if not server_busy:
                server_busy = True
                starts[customer] = time
                service = float(rng.exponential(mean_service))
                finish = time + service
                finishes[customer] = finish
                heapq.heappush(events, (finish, 1, customer))
                log.append((len(log) + 1, "arrival", time, customer + 1, "server mulai"))
            else:
                queue.append(customer)
                log.append((len(log) + 1, "arrival", time, customer + 1, "masuk antrean"))
        else:
            log.append((len(log) + 1, "departure", time, customer + 1, "pelayanan selesai"))
            if queue:
                next_customer = queue.pop(0)
                starts[next_customer] = time
                service = float(rng.exponential(mean_service))
                finish = time + service
                finishes[next_customer] = finish
                heapq.heappush(events, (finish, 1, next_customer))
            else:
                server_busy = False

    waits = starts - arrivals
    total_time = float(np.max(finishes))
    return DesResult(
        event_log=log,
        arrival_times=arrivals,
        start_times=starts,
        finish_times=finishes,
        waits=waits,
        total_time=total_time,
    )


SPEC = {
    "title": "Discrete Event Simulation (DES)",
    "objective": "Mensimulasikan antrean pelayanan tunggal berdasarkan urutan kejadian.",
    "theory": (
        "DES memindahkan simulation clock ke waktu kejadian berikutnya. "
        "Arrival menambah entitas atau antrean; departure menyelesaikan pelayanan."
    ),
    "formula": "Mulai = maks(Kedatangan, Waktu selesai server)\nTunggu = Mulai - Kedatangan",
    "fields": [
        ("Jumlah pelanggan", "20", "int"),
        ("Rata-rata antar kedatangan", "2.0", "float"),
        ("Rata-rata waktu pelayanan", "1.5", "float"),
        ("Random seed", "42", "int"),
    ],
}
