# SPL-47822 Open Release

This repository contains the open, non-core utilities associated with the
SPL-47822-2026 resubmission. It is intended to support reproducibility of the
reported evaluation tables without releasing the proprietary policy planner or
training code.

## Included

- Seed-level metric aggregation.
- Task-oriented score conversion.
- Paired baseline/selected comparison utilities.
- CSV schema checks for the cloth, dough, and liquid audit records.
- Reproducibility examples for the reported seed dispersion table.

## Not Included

- The closed PA-MPC planner.
- Training checkpoints.
- Proprietary simulator-control glue.
- Internal hyperparameter search scripts.

## Release Boundary

This release is intentionally limited to the non-core evaluation algorithms needed
to audit the paper tables. It does not expose the private planner, learned policy
weights, simulator-control bridge, or internal search scripts.

The manuscript records this boundary as a code-availability note: the open package
contains seed aggregation, oriented-delta, dispersion-check, and CSV validation
utilities, while the core PA-MPC components are withheld.

## Usage

```bash
python -m spl47822_open.audit examples/seed_values.csv
```

The expected CSV columns are:

```text
task,metric,orientation,role,variant,seed,value
```

`orientation` is either `lower` or `higher`. Positive oriented deltas always
favor the selected variant.
