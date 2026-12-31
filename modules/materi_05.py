from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class DistributionResult:
    name: str
    samples: np.ndarray
    empirical_mean: float
    empirical_variance: float
    empirical_std: float
    theoretical_mean: float
    theoretical_variance: float
    theoretical_std: float


def sample_distribution(name: str, sample_count: int, parameter1: float, parameter2: float, seed: int) -> DistributionResult:
    name = name.strip().lower()
    if not isinstance(sample_count, (int, np.integer)) or isinstance(sample_count, bool) or sample_count < 1:
        raise ValueError("Jumlah sampel harus bilangan bulat positif.")
    if not isinstance(seed, (int, np.integer)):
        raise ValueError("Random seed harus bilangan bulat.")
    if not math.isfinite(float(parameter1)) or not math.isfinite(float(parameter2)):
        raise ValueError("Parameter distribusi harus bernilai hingga.")

    rng = np.random.default_rng(seed)

    if name in ("uniform", "seragam"):
        low, high = parameter1, parameter2
        if high <= low:
            raise ValueError("Nilai maksimum uniform harus lebih besar dari minimum.")
        samples = rng.uniform(low, high, sample_count)
        theoretical_mean = (low + high) / 2.0
        theoretical_variance = (high - low) ** 2 / 12.0
    elif name == "normal":
        mean, std = parameter1, parameter2
        if std < 0:
            raise ValueError("Standar deviasi normal tidak boleh negatif.")
        samples = rng.normal(mean, std, sample_count)
        theoretical_mean = mean
        theoretical_variance = std ** 2
    elif name == "binomial":
        n, probability = int(parameter1), parameter2
        if n < 0 or parameter1 != n:
            raise ValueError("Jumlah percobaan binomial harus bilangan bulat non-negatif.")
        if not 0 <= probability <= 1:
            raise ValueError("Probabilitas binomial harus berada dalam rentang [0, 1].")
        samples = rng.binomial(n, probability, sample_count)
        theoretical_mean = n * probability
        theoretical_variance = n * probability * (1 - probability)
    elif name == "poisson":
        lam = parameter1
        if lam < 0:
            raise ValueError("Parameter Poisson (lambda) harus non-negatif.")
        samples = rng.poisson(lam, sample_count)
        theoretical_mean = lam
        theoretical_variance = lam
    elif name in ("exponential", "eksponensial"):
        scale = parameter1
        if scale <= 0:
            raise ValueError("Skala eksponensial harus positif.")
        samples = rng.exponential(scale, sample_count)
        theoretical_mean = scale
        theoretical_variance = scale ** 2
    else:
        raise ValueError("Distribusi harus uniform, normal, binomial, poisson, atau exponential.")

    empirical_variance = float(np.var(samples, ddof=0))
    theoretical_std = math.sqrt(theoretical_variance)
    return DistributionResult(
        name=name,
        samples=samples,
        empirical_mean=float(np.mean(samples)),
        empirical_variance=empirical_variance,
        empirical_std=float(math.sqrt(empirical_variance)),
        theoretical_mean=float(theoretical_mean),
        theoretical_variance=float(theoretical_variance),
        theoretical_std=float(theoretical_std),
    )


SPEC = {
    "title": "Probabilitas dan Distribusi Probabilitas",
    "objective": "Mendemonstrasikan sampel empiris dan nilai teoritis lima distribusi.",
    "theory": (
        "Distribusi menjelaskan probabilitas nilai keluaran. Histogram menunjukkan frekuensi sampel "
        "sedangkan mean dan variance membandingkan karakteristik empiris dengan teori."
    ),
    "formula": (
        "Uniform: E=(a+b)/2, Var=(b-a)^2/12\n"
        "Normal: E=μ, Var=σ²\n"
        "Binomial: E=np, Var=np(1-p)\n"
        "Poisson: E=λ, Var=λ\n"
        "Eksponensial: E=β, Var=β²"
    ),
    "fields": [
        ("Distribusi", "normal", "str"),
        ("Jumlah sampel", "5000", "int"),
        ("Parameter 1", "0", "float"),
        ("Parameter 2", "1", "float"),
        ("Random seed", "42", "int"),
    ],
}
