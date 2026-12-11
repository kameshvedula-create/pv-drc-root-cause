from __future__ import annotations

import json
import random
from pathlib import Path

from .schema import Rect, RootCause, Rule, ViolationCase


CAUSES = tuple(RootCause)


def _context(cause: RootCause) -> dict[str, bool]:
    return {
        "has_short_jog": cause == RootCause.RESIDUAL_JOG,
        "high_local_density": cause == RootCause.CONGESTION,
        "touches_pin_access": cause == RootCause.PIN_ACCESS,
        "near_fixed_obstruction": cause == RootCause.FIXED_OBSTRUCTION,
        "near_via_or_cut": cause == RootCause.VIA_PROXIMITY,
        "ambiguous_evidence": cause == RootCause.UNSUPPORTED,
    }


def generate_cases(count: int, seed: int = 7) -> list[ViolationCase]:
    rng = random.Random(seed)
    cases: list[ViolationCase] = []
    designs = ("gcd", "aes", "ibex")
    for index in range(count):
        cause = CAUSES[index % len(CAUSES)]
        minimum = rng.choice((40, 48, 56))
        width = rng.choice((30, 40, 50))
        height = rng.choice((80, 100, 120))
        actual_gap = rng.randint(5, minimum - 1)
        x0 = rng.randint(0, 500)
        y0 = rng.randint(0, 500)
        left = Rect("shape_a", "net_a", "met1", x0, y0, x0 + width, y0 + height, movable=False)
        right = Rect(
            "shape_b", "net_b", "met1",
            x0 + width + actual_gap, y0,
            x0 + 2 * width + actual_gap, y0 + height,
            movable=cause != RootCause.FIXED_OBSTRUCTION,
            protected=cause == RootCause.FIXED_OBSTRUCTION,
        )
        cases.append(
            ViolationCase(
                case_id=f"spacing-{index:04d}",
                design_id=designs[index % len(designs)],
                motif_id=f"parallel-{index % 12:02d}",
                rule=Rule("MET1.SPACING", "met1", minimum),
                shapes=[left, right],
                expected_root_cause=cause,
                context=_context(cause),
                causal_shape_ids=["shape_a", "shape_b"],
                metadata={"generator_seed": seed, "actual_gap": actual_gap, "synthetic": True},
            )
        )
    rng.shuffle(cases)
    return cases


def write_jsonl(cases: list[ViolationCase], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        for case in cases:
            handle.write(json.dumps(case.to_dict(), sort_keys=True) + "\n")


def read_jsonl(path: Path) -> list[ViolationCase]:
    with path.open(encoding="utf-8") as handle:
        return [ViolationCase.from_dict(json.loads(line)) for line in handle if line.strip()]
