from __future__ import annotations

from dataclasses import dataclass
from statistics import mean, stdev
from typing import Iterable, Sequence


@dataclass(frozen=True)
class Summary:
    mean: float
    std: float
    value_range: float


def summarize_values(values: Iterable[float]) -> Summary:
    vals = list(values)
    if not vals:
        raise ValueError("values must not be empty")
    return Summary(
        mean=mean(vals),
        std=stdev(vals) if len(vals) > 1 else 0.0,
        value_range=max(vals) - min(vals),
    )


def oriented_delta(
    baseline_mean: float,
    selected_mean: float,
    orientation: str,
) -> float:
    if orientation == "lower":
        return baseline_mean - selected_mean
    if orientation == "higher":
        return selected_mean - baseline_mean
    raise ValueError("orientation must be 'lower' or 'higher'")


def normalized_scores(values: Sequence[float], orientation: str) -> list[float]:
    if not values:
        raise ValueError("values must not be empty")
    lo = min(values)
    hi = max(values)
    if hi == lo:
        return [1.0 for _ in values]
    if orientation == "higher":
        return [(v - lo) / (hi - lo) for v in values]
    if orientation == "lower":
        return [(hi - v) / (hi - lo) for v in values]
    raise ValueError("orientation must be 'lower' or 'higher'")
