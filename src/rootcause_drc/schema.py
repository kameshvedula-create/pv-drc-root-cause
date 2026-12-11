from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class RootCause(str, Enum):
    RESIDUAL_JOG = "residual_jog"
    CONGESTION = "routing_congestion"
    PIN_ACCESS = "pin_access"
    FIXED_OBSTRUCTION = "fixed_obstruction"
    VIA_PROXIMITY = "via_proximity"
    UNSUPPORTED = "unsupported_or_ambiguous"


@dataclass(frozen=True)
class Rect:
    shape_id: str
    net: str
    layer: str
    x1: int
    y1: int
    x2: int
    y2: int
    movable: bool = True
    protected: bool = False

    def __post_init__(self) -> None:
        if self.x1 >= self.x2 or self.y1 >= self.y2:
            raise ValueError(f"invalid rectangle {self.shape_id}")

    def shifted(self, dx: int, dy: int) -> "Rect":
        data = asdict(self)
        data.update(x1=self.x1 + dx, x2=self.x2 + dx, y1=self.y1 + dy, y2=self.y2 + dy)
        return Rect(**data)


@dataclass(frozen=True)
class Rule:
    rule_id: str
    layer: str
    minimum_spacing: int


@dataclass
class ViolationCase:
    case_id: str
    design_id: str
    motif_id: str
    rule: Rule
    shapes: list[Rect]
    expected_root_cause: RootCause
    context: dict[str, bool]
    causal_shape_ids: list[str]
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["expected_root_cause"] = self.expected_root_cause.value
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ViolationCase":
        return cls(
            case_id=data["case_id"],
            design_id=data["design_id"],
            motif_id=data["motif_id"],
            rule=Rule(**data["rule"]),
            shapes=[Rect(**shape) for shape in data["shapes"]],
            expected_root_cause=RootCause(data["expected_root_cause"]),
            context=dict(data["context"]),
            causal_shape_ids=list(data["causal_shape_ids"]),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass(frozen=True)
class Diagnosis:
    root_cause: RootCause
    confidence: float
    evidence: tuple[str, ...]
    abstain: bool = False


@dataclass(frozen=True)
class RepairAction:
    action_type: str
    shape_id: str
    dx: int
    dy: int
    reason: str


@dataclass(frozen=True)
class VerificationResult:
    accepted: bool
    remaining_violations: int
    new_violations: int
    connectivity_preserved: bool
    protected_shapes_preserved: bool
    reasons: tuple[str, ...]
