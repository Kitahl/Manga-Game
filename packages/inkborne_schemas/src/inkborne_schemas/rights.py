from enum import StrEnum
from pydantic import Field
from .base import FrozenStrictModel, Sha256

class SummaryStatus(StrEnum):
    GREEN = "GREEN"
    YELLOW = "YELLOW"
    RED = "RED"
    DENY_PRODUCTION = "DENY_PRODUCTION"

class LineageEvidence(StrEnum):
    REVIEWED = "REVIEWED"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    INCOMPLETE = "INCOMPLETE"
    NOT_APPLICABLE = "NOT_APPLICABLE"

class RightsVector(FrozenStrictModel):
    code_commercial_use: bool | None
    weights_commercial_use: bool | None
    train_or_modify: bool | None
    output_commercial_use: bool | None
    redistribute: bool | None
    ship_rights: bool | None
    lineage_evidence: LineageEvidence

class ComponentRule(FrozenStrictModel):
    component_id: str
    revision: str
    sha256: Sha256
    kind: str
    summary_status: SummaryStatus
    rights: RightsVector
    evidence: tuple[str, ...] = Field(default_factory=tuple)
    notes: str = ""
