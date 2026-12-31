from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class ServiceResult:
    customers: np.ndarray
    arrival_times: np.ndarray
    service_times: np.ndarray
    start_times: np.ndarray
    finish_times: np.ndarray
    total_process_time: float
    completed_customers: int


def simulate_service(customer_count: int, arrival_interval: float, service_time: float) -> ServiceResult:
    """Simulates one-server deterministic customer service."""
    if not isinstance(customer_count, (int, np.integer)) or isinstance(customer_count, bool):
        raise ValueError("Jumlah pelanggan harus berupa bilangan bulat.")
    if not math.isfinite(float(arrival_interval)):
        raise ValueError("Waktu kedatangan harus berupa nilai hingga.")
    if not math.isfinite(float(service_time)):
        raise ValueError("Waktu pelayanan harus berupa nilai hingga.")
    if customer_count < 1:
        raise ValueError("Jumlah pelanggan harus minimal 1.")
    if arrival_interval < 0:
        raise ValueError("Waktu kedatangan tidak boleh negatif.")
    if service_time <= 0:
        raise ValueError("Waktu pelayanan harus lebih besar dari 0.")

    customers = np.arange(1, customer_count + 1)
    arrival_times = np.empty(customer_count, dtype=float)
    max_float = np.finfo(float).max
    for index in range(customer_count):
        if index and arrival_interval > max_float / index:
            raise ValueError("Jadwal kedatangan melampaui rentang bilangan hingga.")
        arrival_times[index] = index * arrival_interval
    start_times = np.empty(customer_count, dtype=float)
    finish_times = np.empty(customer_count, dtype=float)

    for index in range(customer_count):
        previous_finish = finish_times[index - 1] if index > 0 else 0.0
        start_times[index] = max(arrival_times[index], previous_finish)
        if start_times[index] > np.finfo(float).max - service_time:
            raise ValueError("Jadwal pelayanan melampaui rentang bilangan hingga.")
        finish_times[index] = start_times[index] + service_time
        if not math.isfinite(start_times[index]):
            raise ValueError("Jadwal pelayanan melampaui rentang bilangan hingga.")

    return ServiceResult(
        customers=customers,
        arrival_times=arrival_times,
        service_times=np.full(customer_count, service_time),
        start_times=start_times,
        finish_times=finish_times,
        total_process_time=float(finish_times[-1]),
        completed_customers=customer_count,
    )


SPEC = {
    "title": "Konsep Sistem dan Identifikasi Masalah",
    "objective": "Memahami input, proses, output, entitas, sumber daya, dan batasan pada sistem pelayanan.",
    "theory": (
        "Sistem pelayanan memiliki pelanggan sebagai entitas, kedatangan sebagai input, petugas sebagai "
        "sumber daya, dan penyelesaian pelayanan sebagai output."
    ),
    "formula": "Mulai pelayanan = maks(Waktu kedatangan, Waktu selesai sebelumnya)\nSelesai = Mulai + Waktu pelayanan",
    "fields": [
        ("Jumlah pelanggan", "8", "int"),
        ("Interval kedatangan", "2.0", "float"),
        ("Waktu pelayanan", "3.0", "float"),
    ],
}
