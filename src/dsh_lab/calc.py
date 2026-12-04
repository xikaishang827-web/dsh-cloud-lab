"""Small helpers used by the CI smoke tests."""


def add(a: int, b: int) -> int:
    return a + b


def fib(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def normalize_name(name: str) -> str:
    parts = [p for p in name.replace("_", " ").split() if p]
    return " ".join(p.capitalize() for p in parts)
