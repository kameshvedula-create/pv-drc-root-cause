from __future__ import annotations

from collections import Counter
from dataclasses import asdict
from typing import Any

from .baseline import diagnose
from .repair import apply_action, plan_repair
from .schema import RootCause, ViolationCase
from .verify import verify_transaction


def _macro_f1(labels: list[RootCause], predictions: list[RootCause]) -> float:
    scores = []
    for cause in RootCause:
        tp = sum(y == cause and p == cause for y, p in zip(labels, predictions))
        fp = sum(y != cause and p == cause for y, p in zip(labels, predictions))
        fn = sum(y == cause and p != cause for y, p in zip(labels, predictions))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        scores.append(2 * precision * recall / (precision + recall) if precision + recall else 0.0)
    return sum(scores) / len(scores)


def evaluate(cases: list[ViolationCase]) -> dict[str, Any]:
    labels: list[RootCause] = []
    predictions: list[RootCause] = []
    attempted = accepted = regressions = abstained = 0
    causes = Counter()
    records = []
    for case in cases:
        diagnosis = diagnose(case)
        labels.append(case.expected_root_cause)
        predictions.append(diagnosis.root_cause)
        causes[case.expected_root_cause.value] += 1
        if diagnosis.abstain:
            abstained += 1
        action = plan_repair(case, diagnosis)
        verification = None
        if action is not None:
            attempted += 1
            candidate = apply_action(case, action)
            verification = verify_transaction(case, candidate)
            accepted += int(verification.accepted)
            regressions += int(verification.new_violations > 0 or not verification.connectivity_preserved)
        records.append({
            "case_id": case.case_id,
            "label": case.expected_root_cause.value,
            "prediction": diagnosis.root_cause.value,
            "confidence": diagnosis.confidence,
            "abstained": diagnosis.abstain,
            "action": asdict(action) if action else None,
            "verification": asdict(verification) if verification else None,
        })
    return {
        "status": "harness_validation_only",
        "warning": "Synthetic labels share explicit generator features with the baseline; do not report as model performance.",
        "case_count": len(cases),
        "designs": sorted({case.design_id for case in cases}),
        "class_distribution": dict(sorted(causes.items())),
        "diagnosis": {
            "macro_f1": round(_macro_f1(labels, predictions), 6),
            "accuracy": round(sum(y == p for y, p in zip(labels, predictions)) / len(cases), 6) if cases else 0.0,
            "abstention_rate": round(abstained / len(cases), 6) if cases else 0.0,
        },
        "repair": {
            "attempted": attempted,
            "accepted": accepted,
            "validated_closure_rate": round(accepted / attempted, 6) if attempted else 0.0,
            "accepted_regressions": regressions,
        },
        "records": records,
    }
