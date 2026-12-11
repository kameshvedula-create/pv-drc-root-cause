from __future__ import annotations

from .schema import Diagnosis, RootCause, ViolationCase


FEATURE_ORDER = (
    ("ambiguous_evidence", RootCause.UNSUPPORTED),
    ("near_fixed_obstruction", RootCause.FIXED_OBSTRUCTION),
    ("near_via_or_cut", RootCause.VIA_PROXIMITY),
    ("touches_pin_access", RootCause.PIN_ACCESS),
    ("has_short_jog", RootCause.RESIDUAL_JOG),
    ("high_local_density", RootCause.CONGESTION),
)


def diagnose(case: ViolationCase, abstain_threshold: float = 0.75) -> Diagnosis:
    active = [(name, cause) for name, cause in FEATURE_ORDER if case.context.get(name, False)]
    if len(active) != 1:
        return Diagnosis(
            RootCause.UNSUPPORTED,
            0.55 if active else 0.35,
            ("conflicting context features" if active else "no supported causal feature",),
            abstain=True,
        )
    feature, cause = active[0]
    confidence = 0.99 if cause != RootCause.UNSUPPORTED else 0.60
    return Diagnosis(cause, confidence, (f"context.{feature}=true",), confidence < abstain_threshold)
