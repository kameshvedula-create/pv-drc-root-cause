# RootCauseDRC

An open research harness for separating **DRC root-cause diagnosis** from
**verified layout repair**. The central hypothesis is that a repair agent is
safer when it predicts an engineering cause, selects a bounded typed action,
and commits the action only after independent regression checks.

The current milestone is deliberately small and reproducible. It implements a
synthetic same-layer metal-spacing benchmark, a deterministic diagnosis
baseline, transactional rectangle-shift repairs, and an independent verifier.
It is scaffolding for real SKY130/OpenROAD/KLayout experiments—not evidence of
production-node performance.

## Quick start

Requires Python 3.10+ and no third-party packages.

```bash
python -m rootcause_drc.cli generate --output data/spacing_cases.jsonl --count 200 --seed 7
python -m rootcause_drc.cli evaluate --input data/spacing_cases.jsonl --output results/milestone1.json
python -m unittest discover -s tests -v
```

When running from a source checkout without installation:

```bash
PYTHONPATH=src python -m rootcause_drc.cli generate --output data/spacing_cases.jsonl --count 200 --seed 7
PYTHONPATH=src python -m rootcause_drc.cli evaluate --input data/spacing_cases.jsonl --output results/milestone1.json
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Current scope

- Causally labeled local cases with clean/faulty/repaired geometry
- Root causes: residual jog, congestion, pin access, fixed obstruction, via
  proximity, and unsupported/ambiguous
- Design-disjoint dataset grouping metadata
- Rule/geometry diagnosis baseline with confidence and abstention
- Typed `shift_shape` repair action
- Transactional acceptance requiring violation removal, no new violations,
  unchanged net identity, and unchanged protected shapes
- Machine-readable metrics for diagnosis, repair safety, and abstention

## Research guardrail

Synthetic labels are generated from the same explicit context attributes used
by the baseline. High scores validate the harness only. They must not be
reported as learned-model accuracy. The first publishable evidence requires
independent checker output on design-disjoint routed layouts.

See [paper/draft.md](paper/draft.md) for the working manuscript and
[docs/roadmap.md](docs/roadmap.md) for the experiment plan.
