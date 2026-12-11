from __future__ import annotations

from itertools import combinations

from .schema import Rect, Rule


def axis_gap(a1: int, a2: int, b1: int, b2: int) -> int:
    if a2 < b1:
        return b1 - a2
    if b2 < a1:
        return a1 - b2
    return 0


def spacing(a: Rect, b: Rect) -> int:
    """Chebyshev spacing for Manhattan rectangles; overlap has distance zero."""
    return max(axis_gap(a.x1, a.x2, b.x1, b.x2), axis_gap(a.y1, a.y2, b.y1, b.y2))


def spacing_violations(shapes: list[Rect], rule: Rule) -> set[tuple[str, str]]:
    violations: set[tuple[str, str]] = set()
    eligible = [shape for shape in shapes if shape.layer == rule.layer]
    for a, b in combinations(eligible, 2):
        if a.net == b.net:
            continue
        if spacing(a, b) < rule.minimum_spacing:
            violations.add(tuple(sorted((a.shape_id, b.shape_id))))
    return violations
