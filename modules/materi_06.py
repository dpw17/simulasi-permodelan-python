from dataclasses import dataclass
import random
import numpy as np


@dataclass(frozen=True)
class RandomGeneratorResult:
    lcg_values: np.ndarray
    python_values: np.ndarray
    lcg_uniform: np.ndarray
    python_uniform: np.ndarray


def generate_random_numbers(seed: int, multiplier: int, increment: int, modulus: int, count: int) -> RandomGeneratorResult:
    if not isinstance(modulus, (int, np.integer)) or isinstance(modulus, bool) or modulus <= 0:
        raise ValueError("Modulus (m) harus bilangan bulat positif.")
    if modulus > np.iinfo(np.int64).max:
        raise ValueError("Modulus tidak boleh melebihi kapasitas bilangan bulat 64-bit.")
    if not isinstance(seed, (int, np.integer)) or isinstance(seed, bool) or not 0 <= seed < modulus:
        raise ValueError("Seed harus berada pada rentang 0 sampai m-1.")
    if not isinstance(multiplier, (int, np.integer)) or isinstance(multiplier, bool) or multiplier < 0:
        raise ValueError("Multiplier (a) harus bilangan bulat non-negatif.")
    if not isinstance(increment, (int, np.integer)) or isinstance(increment, bool) or increment < 0:
        raise ValueError("Increment (c) harus bilangan bulat non-negatif.")
    if not isinstance(count, (int, np.integer)) or isinstance(count, bool) or count < 1:
        raise ValueError("Jumlah bilangan acak harus positif.")

    x = int(seed)
    lcg_uniform = np.empty(count, dtype=float)
    lcg_values = np.empty(count, dtype=np.int64)
    for i in range(count):
        x = (int(multiplier) * x + int(increment)) % int(modulus)
        lcg_values[i] = x
        lcg_uniform[i] = x / modulus

    python_rng = random.Random(seed)
    python_uniform = np.asarray([python_rng.random() for _ in range(count)], dtype=float)
    return RandomGeneratorResult(
        lcg_values=lcg_values,
        python_values=python_uniform,
        lcg_uniform=lcg_uniform,
        python_uniform=python_uniform,
    )


SPEC = {
    "title": "Bilangan Acak dan Random Number Generation",
    "objective": "Memahami LCG dan pembanding Python RNG sebagai pseudorandom generator.",
    "theory": (
        "LCG menghasilkan nilai dengan relasi rekursif X(n+1)=(aX(n)+c) mod m. "
        "Python random menggunakan generator pseudorandom dan dapat direproduksi melalui seed."
    ),
    "formula": "X(n+1) = (aX(n) + c) mod m\nU(n) = X(n)/m",
    "fields": [
        ("Seed", "42", "int"),
        ("Multiplier (a)", "1664525", "int"),
        ("Increment (c)", "1013904223", "int"),
        ("Modulus (m)", "4294967296", "int"),
        ("Jumlah bilangan", "1000", "int"),
    ],
}
