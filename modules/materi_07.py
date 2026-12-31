from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class MonteCarloPiResult:
    x: np.ndarray
    y: np.ndarray
    inside: np.ndarray
    total_points: int
    inside_count: int
    outside_count: int
    estimate: float
    absolute_error: float
    convergence_points: np.ndarray
    convergence_estimates: np.ndarray


def estimate_pi(sample_count: int, seed: int) -> MonteCarloPiResult:
    if not isinstance(sample_count, (int, np.integer)) or isinstance(sample_count, bool) or sample_count < 1:
        raise ValueError("Jumlah sampel harus bilangan bulat positif.")
    if not isinstance(seed, (int, np.integer)):
        raise ValueError("Random seed harus bilangan bulat.")

    rng = np.random.default_rng(seed)
    x = rng.uniform(-1.0, 1.0, sample_count)
    y = rng.uniform(-1.0, 1.0, sample_count)
    inside = x * x + y * y <= 1.0
    inside_count = int(np.count_nonzero(inside))
    estimate = 4.0 * inside_count / sample_count

    cumulative_inside = np.cumsum(inside)
    points = np.arange(1, sample_count + 1)
    convergence = 4.0 * cumulative_inside / points
    return MonteCarloPiResult(
        x=x,
        y=y,
        inside=inside,
        total_points=sample_count,
        inside_count=inside_count,
        outside_count=sample_count - inside_count,
        estimate=float(estimate),
        absolute_error=float(abs(estimate - math.pi)),
        convergence_points=points,
        convergence_estimates=convergence,
    )


SPEC = {
    "title": "Simulasi Monte Carlo",
    "objective": "Memperkirakan nilai pi menggunakan pengambilan titik acak dalam persegi.",
    "theory": (
        "Rasio luas lingkaran berjari-jari 1 terhadap persegi [-1,1]×[-1,1] adalah pi/4. "
        "Oleh karena itu estimasi pi diperoleh dari empat kali rasio titik di dalam lingkaran."
    ),
    "formula": "π ≈ 4 × (jumlah titik di dalam lingkaran / total titik)",
    "fields": [
        ("Jumlah sampel", "10000", "int"),
        ("Random seed", "42", "int"),
    ],
}
