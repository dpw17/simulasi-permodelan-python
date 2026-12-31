from dataclasses import dataclass
from collections import deque
import heapq
import math
import numpy as np


@dataclass(frozen=True)
class MmCResult:
    arrival_times: np.ndarray
    start_times: np.ndarray
    finish_times: np.ndarray
    waits: np.ndarray
    times_in_system: np.ndarray
    average_wait: float
    average_system_time: float
    average_queue_length: float
    average_in_system: float
    utilization: float
    served_count: int
    stable: bool
    theoretical_wait: float
    theoretical_system_time: float
    theoretical_queue_length: float
    theoretical_in_system: float
    theoretical_utilization: float


def erlang_c(arrival_rate: float, service_rate: float, servers: int) -> tuple:
    traffic = arrival_rate / service_rate
    utilization = traffic / servers
    if utilization >= 1:
        return float("inf"), float("inf"), float("inf"), float("inf"), utilization

    sum_terms = sum(traffic ** k / math.factorial(k) for k in range(servers))
    last_term = traffic ** servers / math.factorial(servers)
    denominator = sum_terms + last_term * servers * service_rate / (servers * service_rate - arrival_rate)
    p0 = 1.0 / denominator
    c_prob = last_term * servers * service_rate / (servers * service_rate - arrival_rate) * p0
    lq = c_prob * arrival_rate / (servers * service_rate - arrival_rate)
    wq = lq / arrival_rate
    w = wq + 1.0 / service_rate
    l = arrival_rate * w
    return wq, w, lq, l, utilization


def simulate_mm_c(
    customer_count: int,
    arrival_rate: float,
    service_rate: float,
    server_count: int,
    seed: int,
) -> MmCResult:
    if not isinstance(customer_count, (int, np.integer)) or isinstance(customer_count, bool) or customer_count < 1:
        raise ValueError("Jumlah pelanggan harus bilangan bulat positif.")
    if not math.isfinite(arrival_rate) or arrival_rate <= 0:
        raise ValueError("Arrival rate harus positif.")
    if not math.isfinite(service_rate) or service_rate <= 0:
        raise ValueError("Service rate per server harus positif.")
    if not isinstance(server_count, (int, np.integer)) or isinstance(server_count, bool) or server_count < 1:
        raise ValueError("Jumlah server harus bilangan bulat positif.")
    if not isinstance(seed, (int, np.integer)):
        raise ValueError("Random seed harus bilangan bulat.")

    capacity = server_count * service_rate
    stable = arrival_rate < capacity
    rng = np.random.default_rng(seed)
    arrivals = np.empty(customer_count, dtype=float)
    starts = np.empty(customer_count, dtype=float)
    finishes = np.empty(customer_count, dtype=float)

    event_heap = []
    clock = 0.0
    for i in range(customer_count):
        clock += float(rng.exponential(1.0 / arrival_rate))
        arrivals[i] = clock
        heapq.heappush(event_heap, (clock, 0, i))

    queue = deque()
    busy = 0
    previous_time = 0.0
    queue_area = 0.0
    system_area = 0.0
    busy_area = 0.0

    while event_heap:
        time, kind, customer = heapq.heappop(event_heap)
        elapsed = time - previous_time
        queue_area += len(queue) * elapsed
        system_area += (len(queue) + busy) * elapsed
        busy_area += busy * elapsed
        previous_time = time

        if kind == 0:
            if busy < server_count:
                busy += 1
                starts[customer] = time
                finish = time + float(rng.exponential(1.0 / service_rate))
                finishes[customer] = finish
                heapq.heappush(event_heap, (finish, 1, customer))
            else:
                queue.append(customer)
        else:
            busy -= 1
            if queue:
                next_customer = queue.popleft()
                busy += 1
                starts[next_customer] = time
                finish = time + float(rng.exponential(1.0 / service_rate))
                finishes[next_customer] = finish
                heapq.heappush(event_heap, (finish, 1, next_customer))

    total_time = float(np.max(finishes))
    elapsed = total_time - previous_time
    queue_area += len(queue) * elapsed
    system_area += (len(queue) + busy) * elapsed
    busy_area += busy * elapsed

    waits = starts - arrivals
    times_in_system = finishes - arrivals
    average_wait = float(np.mean(waits))
    average_system_time = float(np.mean(times_in_system))
    average_queue_length = queue_area / total_time if total_time > 0 else 0.0
    average_in_system = system_area / total_time if total_time > 0 else 0.0
    utilization = busy_area / (server_count * total_time) if total_time > 0 else 0.0

    twq, tw, tlq, tl, theoretical_util = erlang_c(arrival_rate, service_rate, server_count)
    return MmCResult(
        arrival_times=arrivals,
        start_times=starts,
        finish_times=finishes,
        waits=waits,
        times_in_system=times_in_system,
        average_wait=average_wait,
        average_system_time=average_system_time,
        average_queue_length=average_queue_length,
        average_in_system=average_in_system,
        utilization=utilization,
        served_count=customer_count,
        stable=stable,
        theoretical_wait=twq,
        theoretical_system_time=tw,
        theoretical_queue_length=tlq,
        theoretical_in_system=tl,
        theoretical_utilization=theoretical_util,
    )


SPEC = {
    "title": "Pemodelan Sistem Antrean",
    "objective": "Mengukur kinerja antrean M/M/c melalui DES dan membandingkannya dengan Erlang C.",
    "theory": (
        "Kedatangan berdistribusi Poisson, waktu antar kedatangan eksponensial, pelayanan eksponensial, "
        "dan c server melayani FIFO. Sistem stabil jika lambda < c×mu."
    ),
    "formula": (
        "Lq = ErlangC × λ/(cμ-λ)\nWq = Lq/λ\nW = Wq+1/μ\nL = λW\nρ = λ/(cμ)"
    ),
    "fields": [
        ("Jumlah pelanggan", "1000", "int"),
        ("Arrival rate (lambda)", "0.8", "float"),
        ("Service rate per server (mu)", "1.0", "float"),
        ("Jumlah server (c)", "1", "int"),
        ("Random seed", "42", "int"),
    ],
}
