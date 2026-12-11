from __future__ import annotations

from dataclasses import replace

from .geometry import spacing
from .schema import Diagnosis, RepairAction, RootCause, ViolationCase


def plan_repair(case: ViolationCase, diagnosis: Diagnosis) -> RepairAction | None:
    if diagnosis.abstain or diagnosis.root_cause in {RootCause.UNSUPPORTED, RootCause.FIXED_OBSTRUCTION}:
        return None
    a, b = case.shapes[:2]
    target = b if b.movable and not b.protected else a if a.movable and not a.protected else None
    if target is None:
        return None
    delta = case.rule.minimum_spacing - spacing(a, b)
    if delta <= 0:
        return None
    direction = 1 if target.x1 >= (a.x1 if target is b else b.x1) else -1
    return RepairAction("shift_shape", target.shape_id, direction * delta, 0, diagnosis.root_cause.value)


def apply_action(case: ViolationCase, action: RepairAction) -> ViolationCase:
    if action.action_type != "shift_shape":
        raise ValueError(f"unsupported action {action.action_type}")
    shapes = []
    found = False
    for shape in case.shapes:
        if shape.shape_id == action.shape_id:
            if not shape.movable or shape.protected:
                raise ValueError(f"shape {shape.shape_id} is not editable")
            shape = shape.shifted(action.dx, action.dy)
            found = True
        shapes.append(shape)
    if not found:
        raise ValueError(f"unknown shape {action.shape_id}")
    return replace(case, shapes=shapes)
