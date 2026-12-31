from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class ComparisonResult:
    time: np.ndarray
    deterministic_discrete: np.ndarray
    stochastic_discrete: np.ndarray
    deterministic_continuous: np.ndarray
    stochastic_continuous: np.ndarray


def simulate_comparison(
    initial_value: float,
    growth_rate: float,
    duration: float,
    steps: int,
    volatility: float,
    seed: int,
) -> ComparisonResult:
    if not math.isfinite(initial_value) or initial_value <= 0:
        raise ValueError("Nilai awal harus positif dan hingga.")
    if not math.isfinite(growth_rate) or growth_rate < 0:
        raise ValueError("Tingkat pertumbuhan/laju kedatangan Poisson harus non-negatif dan hingga.")
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Durasi harus lebih besar dari nol.")
    if not isinstance(steps, (int, np.integer)) or isinstance(steps, bool) or steps < 1:
        raise ValueError("Jumlah langkah harus bilangan bulat positif.")
    if not math.isfinite(volatility) or volatility < 0:
        raise ValueError("Volatilitas tidak boleh negatif.")
    if not isinstance(seed, (int, np.integer)):
        raise ValueError("Seed harus berupa bilangan bulat.")

    rng = np.random.default_rng(seed)
    time = np.linspace(0.0, duration, steps + 1)
    dt = duration / steps

    deterministic_discrete = np.empty(steps + 1, dtype=float)
    deterministic_discrete[0] = initial_value
    try:
        discrete_factor = (1.0 + growth_rate) ** dt
        euler_factor = 1.0 + growth_rate * dt
    except OverflowError as exc:
        raise ValueError("Parameter pertumbuhan melampaui rentang bilangan hingga.") from exc
    if not math.isfinite(discrete_factor) or not math.isfinite(euler_factor):
        raise ValueError("Parameter pertumbuhan menghasilkan faktor numerik yang tidak hingga.")
    for i in range(steps):
        if deterministic_discrete[i] > np.finfo(float).max / discrete_factor:
            raise ValueError("Pertumbuhan diskrit melampaui rentang bilangan hingga.")
        deterministic_discrete[i + 1] = deterministic_discrete[i] * discrete_factor
        if not math.isfinite(deterministic_discrete[i + 1]):
            raise ValueError("Pertumbuhan diskrit melampaui rentang bilangan hingga.")

    poisson_rate = growth_rate * dt
    if not math.isfinite(poisson_rate) or poisson_rate > np.iinfo(np.int64).max:
        raise ValueError("Laju Poisson per langkah melampaui rentang yang didukung.")
    poisson_counts = rng.poisson(poisson_rate, steps)
    stochastic_discrete = np.empty(steps + 1, dtype=float)
    stochastic_discrete[0] = initial_value
    for i, count in enumerate(poisson_counts, start=1):
        stochastic_discrete[i] = stochastic_discrete[i - 1] + count

    deterministic_continuous = np.empty(steps + 1, dtype=float)
    deterministic_continuous[0] = initial_value
    for i in range(steps):
        if deterministic_continuous[i] > np.finfo(float).max / euler_factor:
            raise ValueError("Pertumbuhan Euler melampaui rentang bilangan hingga.")
        deterministic_continuous[i + 1] = deterministic_continuous[i] * euler_factor

    stochastic_continuous = np.empty(steps + 1, dtype=float)
    stochastic_continuous[0] = initial_value
    for i in range(steps):
        z = rng.normal()
        try:
            stochastic_continuous[i + 1] = stochastic_continuous[i] * math.exp(
                (growth_rate - 0.5 * volatility * volatility) * dt
                + volatility * math.sqrt(dt) * z
            )
        except OverflowError as exc:
            raise ValueError("Hasil GBM melampaui rentang bilangan hingga.") from exc

    trajectories = (
        deterministic_discrete,
        stochastic_discrete,
        deterministic_continuous,
        stochastic_continuous,
    )
    if any(not np.all(np.isfinite(values)) for values in trajectories):
        raise ValueError("Hasil simulasi melampaui rentang bilangan hingga.")
    if np.any(stochastic_continuous <= 0):
        raise ValueError("Hasil GBM mengalami underflow; kurangi volatilitas atau durasi.")

    return ComparisonResult(
        time=time,
        deterministic_discrete=deterministic_discrete,
        stochastic_discrete=stochastic_discrete,
        deterministic_continuous=deterministic_continuous,
        stochastic_continuous=stochastic_continuous,
    )


SPEC = {
    "title": "Klasifikasi dan Metode Simulasi",
    "objective": "Membandingkan simulasi deterministik/diskrit dan stokastik/kontinu.",
    "theory": (
        "Diskrit berubah pada titik waktu tertentu; kontinu berubah sepanjang interval. "
        "Deterministik tidak menggunakan variabel acak, sedangkan stokastik menggunakan sampel acak."
    ),
    "formula": (
        "Diskrit deterministik: P[k+1]=P[k](1+r)^Δt (compounding)\n"
        "Diskrit stokastik: N[k+1]=N[k]+Poisson(λΔt) (akumulasi kedatangan)\n"
        "Euler kontinu: P(t+Δt)=P(t)+rP(t)Δt\n"
        "GBM: P(t+Δt)=P(t)exp((r-σ²/2)Δt+σ√Δt Z)"
    ),
    "fields": [
        ("Nilai awal", "100", "float"),
        ("Tingkat pertumbuhan / laju Poisson", "0.08", "float"),
        ("Durasi", "10", "float"),
        ("Jumlah langkah", "100", "int"),
        ("Volatilitas", "0.20", "float"),
        ("Random seed", "42", "int"),
    ],
}
