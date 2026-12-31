from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class InventoryResult:
    periods: np.ndarray
    incoming: np.ndarray
    demand: np.ndarray
    stock: np.ndarray
    unmet_demand: np.ndarray
    total_incoming: float
    total_demand: float
    final_stock: float


def simulate_inventory(initial_stock: float, incoming: float, demand: float, periods: int) -> InventoryResult:
    """Simulates a simple inventory model."""
    if not isinstance(periods, (int, np.integer)) or isinstance(periods, bool):
        raise ValueError("Jumlah periode harus berupa bilangan bulat.")
    if not all(math.isfinite(float(value)) for value in (initial_stock, incoming, demand)):
        raise ValueError("Parameter persediaan harus berupa nilai hingga.")
    if initial_stock < 0:
        raise ValueError("Stok awal tidak boleh negatif.")
    if incoming < 0:
        raise ValueError("Barang masuk tidak boleh negatif.")
    if demand < 0:
        raise ValueError("Permintaan tidak boleh negatif.")
    if periods < 1:
        raise ValueError("Jumlah periode harus minimal 1.")

    periods_array = np.arange(1, periods + 1)
    incoming_array = np.full(periods, incoming, dtype=float)
    demand_array = np.full(periods, demand, dtype=float)
    stock_array = np.empty(periods, dtype=float)
    unmet_array = np.empty(periods, dtype=float)
    stock = float(initial_stock)

    for index in range(periods):
        if stock > np.finfo(float).max - incoming_array[index]:
            raise ValueError("Stok tersedia melampaui rentang bilangan hingga.")
        available = stock + incoming_array[index]
        unmet_array[index] = max(demand_array[index] - available, 0.0)
        stock = max(available - demand_array[index], 0.0)
        stock_array[index] = stock

    max_float = np.finfo(float).max
    if incoming > max_float / periods or demand > max_float / periods:
        raise ValueError("Total persediaan atau permintaan melampaui rentang bilangan hingga.")
    total_incoming = float(incoming * periods)
    total_demand = float(demand * periods)

    return InventoryResult(
        periods=periods_array,
        incoming=incoming_array,
        demand=demand_array,
        stock=stock_array,
        unmet_demand=unmet_array,
        total_incoming=total_incoming,
        total_demand=total_demand,
        final_stock=float(stock_array[-1]),
    )


SPEC = {
    "title": "Pemodelan Sistem",
    "objective": "Mengubah sistem persediaan nyata menjadi model matematis stok per periode.",
    "theory": (
        "Model persediaan menentukan stok akhir dari stok awal, penerimaan barang, dan permintaan. "
        "Permintaan yang melebihi persediaan tersedia dicatat sebagai permintaan tidak terpenuhi."
    ),
    "formula": (
        "Stok Tersedia = Stok Awal + Barang Masuk\n"
        "Stok Akhir = maks(Stok Tersedia - Permintaan, 0)\n"
        "Permintaan Tidak Terpenuhi = maks(Permintaan - Stok Tersedia, 0)"
    ),
    "fields": [
        ("Stok awal", "100", "float"),
        ("Barang masuk per periode", "30", "float"),
        ("Permintaan per periode", "25", "float"),
        ("Jumlah periode", "12", "int"),
    ],
}
