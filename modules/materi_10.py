from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class ReorderInventoryResult:
    days: np.ndarray
    demand: np.ndarray
    incoming: np.ndarray
    order_quantity: np.ndarray
    stock: np.ndarray
    unmet: np.ndarray
    final_stock: float
    total_demand: float
    total_unmet: float
    order_count: int


def simulate_reorder_inventory(
    initial_stock: float,
    reorder_point: float,
    order_up_to: float,
    mean_demand: float,
    lead_time: int,
    days: int,
    seed: int,
) -> ReorderInventoryResult:
    if not math.isfinite(initial_stock) or initial_stock < 0:
        raise ValueError("Stok awal harus non-negatif dan hingga.")
    if not math.isfinite(reorder_point) or reorder_point < 0:
        raise ValueError("Reorder point harus non-negatif.")
    if not math.isfinite(order_up_to) or order_up_to < reorder_point:
        raise ValueError("Order-up-to harus tidak kurang dari reorder point.")
    if not math.isfinite(mean_demand) or mean_demand < 0:
        raise ValueError("Rata-rata permintaan harus non-negatif.")
    if not isinstance(lead_time, (int, np.integer)) or isinstance(lead_time, bool) or lead_time < 1:
        raise ValueError("Lead time harus bilangan bulat positif.")
    if not isinstance(days, (int, np.integer)) or isinstance(days, bool) or days < 1:
        raise ValueError("Jumlah hari harus bilangan bulat positif.")
    if not isinstance(seed, (int, np.integer)):
        raise ValueError("Random seed harus bilangan bulat.")

    rng = np.random.default_rng(seed)
    stock = float(initial_stock)
    pending_orders = {}
    demand_array = np.empty(days, dtype=int)
    incoming_array = np.zeros(days, dtype=float)
    order_array = np.zeros(days, dtype=float)
    stock_array = np.empty(days, dtype=float)
    unmet_array = np.empty(days, dtype=float)
    order_count = 0

    for day in range(days):
        arrivals = pending_orders.pop(day, 0.0)
        stock += arrivals
        incoming_array[day] = arrivals

        demand = int(rng.poisson(mean_demand))
        demand_array[day] = demand
        fulfilled = min(stock, demand)
        unmet_array[day] = demand - fulfilled
        stock -= fulfilled
        stock_array[day] = stock

        pending = sum(pending_orders.values())
        inventory_position = stock + pending
        if inventory_position <= reorder_point:
            quantity = order_up_to - inventory_position
            if quantity > 0:
                arrival_day = day + lead_time
                pending_orders[arrival_day] = pending_orders.get(arrival_day, 0.0) + quantity
                order_array[day] = quantity
                order_count += 1

    return ReorderInventoryResult(
        days=np.arange(1, days + 1),
        demand=demand_array,
        incoming=incoming_array,
        order_quantity=order_array,
        stock=stock_array,
        unmet=unmet_array,
        final_stock=float(stock),
        total_demand=float(demand_array.sum()),
        total_unmet=float(unmet_array.sum()),
        order_count=order_count,
    )


SPEC = {
    "title": "Implementasi Model Simulasi",
    "objective": "Mengintegrasikan stokastik permintaan, reorder point, dan lead time dalam kebijakan (s, S).",
    "theory": (
        "Permintaan harian dinilai acak Poisson. Jika posisi persediaan (stok tersedia ditambah pesanan dalam perjalanan)"
        " turun sampai atau di bawah reorder point s, lakukan pemesanan agar posisi mencapai S."
    ),
    "formula": (
        "Posisi = Stok tersedia + Pesanan dalam perjalanan\n"
        "Jika Posisi <= s: Q = S - Posisi\n"
        "Stok akhir = maks(Stok tersedia - Permintaan, 0)"
    ),
    "fields": [
        ("Stok awal", "100", "float"),
        ("Reorder point (s)", "30", "float"),
        ("Order-up-to (S)", "100", "float"),
        ("Rata-rata permintaan harian", "8", "float"),
        ("Lead time", "3", "int"),
        ("Jumlah hari", "365", "int"),
        ("Random seed", "42", "int"),
    ],
}
