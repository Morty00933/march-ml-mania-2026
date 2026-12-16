"""Illustrate the final transformations without tournament data."""

from math import exp, isfinite, log


def adjust(p, temperature=1.0, low=0.0, high=1.0):
    if not (
        0 <= p <= 1
        and 0 <= low <= high <= 1
        and isfinite(temperature)
        and temperature > 0
    ):
        raise ValueError("Invalid probability, temperature or limits")
    p = max(1e-7, min(1 - 1e-7, p))
    x = log(p / (1 - p)) / temperature
    prob = 1 / (1 + exp(-x)) if x >= 0 else exp(x) / (1 + exp(x))
    return max(low, min(high, prob))


def brier(probabilities, outcomes):
    if not probabilities or len(probabilities) != len(outcomes):
        raise ValueError("One outcome per probability required")
    if any(v not in (0, 1) for v in outcomes) or any(
        not 0 <= p <= 1 for p in probabilities
    ):
        raise ValueError("Invalid probability or outcome")
    return sum((p - y) ** 2 for p, y in zip(probabilities, outcomes)) / len(outcomes)


if __name__ == "__main__":
    for outcome in [1, 0]:
        for name, params in [
            ("Base", (1, 0, 1)),
            ("Sharp", (0.85, 0.02, 0.98)),
            ("Upset", (1.4, 0.1, 0.9)),
            ("Balanced", (0.75, 0.015, 0.985)),
        ]:
            p = [adjust(x, *params) for x in (0.8, 0.6, 0.3)]
            print(outcome, name, round(brier(p, [outcome, 1, 0]), 5))
