from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class PopulationGrowthResult:
    periods: np.ndarray
    populations: np.ndarray
    final_population: float


def simulate_population(initial_population: float, growth_rate: float, periods: int) -> PopulationGrowthResult:
    """Simulates discrete exponential population growth."""
    if not isinstance(periods, (int, np.integer)) or isinstance(periods, bool):
        raise ValueError("Jumlah periode harus berupa bilangan bulat.")
    if not math.isfinite(float(initial_population)):
        raise ValueError("Populasi awal harus berupa nilai hingga.")
    if not math.isfinite(float(growth_rate)):
        raise ValueError("Tingkat pertumbuhan harus berupa nilai hingga.")
    if initial_population < 0:
        raise ValueError("Populasi awal tidak boleh negatif.")
    if growth_rate <= -1:
        raise ValueError("Tingkat pertumbuhan harus lebih besar dari -1.")
    if periods < 0:
        raise ValueError("Jumlah periode tidak boleh negatif.")

    values = [float(initial_population)]
    for _ in range(periods):
        values.append(values[-1] * (1.0 + growth_rate))
        if not math.isfinite(values[-1]):
            raise ValueError("Hasil simulasi melampaui rentang bilangan hingga.")
    return PopulationGrowthResult(
        periods=np.arange(periods + 1),
        populations=np.asarray(values, dtype=float),
        final_population=float(values[-1]),
    )


SPEC = {
    "title": "Konsep Dasar Simulasi dan Pemodelan",
    "objective": "Memahami simulasi sebagai representasi sistem nyata melalui model pertumbuhan populasi diskrit.",
    "theory": (
        "Simulasi adalah eksekusi model sistem untuk mempelajari perilaku sistem dari waktu ke waktu. "
        "Pada materi ini, populasi dimodelkan sebagai proses diskrit eksponensial."
    ),
    "formula": "P(t+1) = P(t) × (1 + r)\nP(t) = P(0) × (1 + r)^t",
    "fields": [
        ("Populasi awal", "100", "float"),
        ("Tingkat pertumbuhan", "0.05", "float"),
        ("Jumlah periode", "20", "int"),
    ],
}
