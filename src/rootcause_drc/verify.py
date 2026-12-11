from __future__ import annotations

from .geometry import spacing_violations
from .schema import VerificationResult, ViolationCase


def verify_transaction(before: ViolationCase, after: ViolationCase) -> VerificationResult:
    before_v = spacing_violations(before.shapes, before.rule)
    after_v = spacing_violations(after.shapes, after.rule)
    new_v = after_v - before_v
    before_by_id = {shape.shape_id: shape for shape in before.shapes}
    after_by_id = {shape.shape_id: shape for shape in after.shapes}
    connectivity = set(before_by_id) == set(after_by_id) and all(
        before_by_id[sid].net == after_by_id[sid].net for sid in before_by_id
    )
    protected = all(
        not shape.protected or after_by_id.get(shape.shape_id) == shape for shape in before.shapes
    )
    reasons: list[str] = []
    if after_v:
        reasons.append("target or residual spacing violation remains")
    if new_v:
        reasons.append("repair introduced a new spacing violation")
    if not connectivity:
        reasons.append("shape identity or net ownership changed")
    if not protected:
        reasons.append("protected geometry changed")
    accepted = not after_v and not new_v and connectivity and protected
    return VerificationResult(accepted, len(after_v), len(new_v), connectivity, protected, tuple(reasons))
