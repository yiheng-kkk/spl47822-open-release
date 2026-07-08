from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

from .metrics import oriented_delta, summarize_values


REQUIRED_COLUMNS = {"task", "metric", "orientation", "role", "variant", "seed", "value"}


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"missing CSV columns: {sorted(missing)}")
        return list(reader)


def summarize_csv(path: Path) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str, str, str], list[float]] = defaultdict(list)
    for row in load_rows(path):
        key = (
            row["task"],
            row["metric"],
            row["orientation"],
            row["role"],
            row["variant"],
        )
        grouped[key].append(float(row["value"]))

    summaries = []
    for (task, metric, orientation, role, variant), values in sorted(grouped.items()):
        summary = summarize_values(values)
        summaries.append(
            {
                "task": task,
                "metric": metric,
                "orientation": orientation,
                "role": role,
                "variant": variant,
                "mean": summary.mean,
                "std": summary.std,
                "range": summary.value_range,
            }
        )
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize SPL-47822 seed records.")
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()

    summaries = summarize_csv(args.csv_path)
    by_task_metric: dict[tuple[str, str], dict[str, object]] = defaultdict(dict)
    for row in summaries:
        by_task_metric[(str(row["task"]), str(row["metric"]))][str(row["role"])] = row

    for row in summaries:
        print(
            f"{row['task']},{row['role']},{row['variant']},"
            f"mean={row['mean']:.4f},std={row['std']:.4f},range={row['range']:.4f}"
        )

    for (_task, _metric), pair in by_task_metric.items():
        if "base" in pair and "selected" in pair:
            base = pair["base"]
            selected = pair["selected"]
            delta = oriented_delta(
                float(base["mean"]),
                float(selected["mean"]),
                str(base["orientation"]),
            )
            print(f"{_task},{_metric},oriented_delta={delta:+.4f}")


if __name__ == "__main__":
    main()
