from __future__ import annotations
from typing import Any, Literal
from pydantic import Field, field_validator, model_validator
from .base import EntityId, FrozenStrictModel, Sha256, StrictModel, UnitFloat
from .rights import RightsVector

class DependencyRef(FrozenStrictModel):
    component_id: EntityId
    revision: str
    sha256: Sha256
    factory_only: bool = True

class ReviewEvent(FrozenStrictModel):
    reviewer: str
    timestamp: str
    decision: Literal["accepted", "rejected", "needs_repair"]
    reason_code: str
    note: str = ""

class CameraMetadata(FrozenStrictModel):
    angle: str
    direction: str

class ContinuityMetadata(FrozenStrictModel):
    location: tuple[str, ...] = ()
    time: tuple[str, ...] = ()
    requires: tuple[str, ...] = ()
    produces: tuple[str, ...] = ()

class StyleMetadata(FrozenStrictModel):
    vector: tuple[UnitFloat, ...]
    confidence: UnitFloat
    human_rated: bool
    tagger_versions: tuple[str, ...] = ()

    @field_validator("vector")
    @classmethod
    def vector_nonempty(cls, value):
        if not value:
            raise ValueError("style vector cannot be empty")
        return value

class PanelSemantics(FrozenStrictModel):
    characters: tuple[EntityId, ...] = ()
    pose: tuple[str, ...] = ()
    action: tuple[str, ...] = ()
    expression: tuple[str, ...] = ()
    shot: str
    camera: CameraMetadata
    narrative_functions: tuple[str, ...]
    continuity: ContinuityMetadata
    style: StyleMetadata

class CandidateAsset(StrictModel):
    schema_version: str = "1.0"
    asset_id: EntityId
    source_kind: Literal["generated", "commissioned", "hand_drawn", "licensed"]
    source_path: str
    source_sha256: Sha256
    generation_recipe_id: EntityId | None = None
    dependency_graph: list[DependencyRef]
    auto_qa: dict[str, Any] = Field(default_factory=dict)
    review_history: list[ReviewEvent] = Field(default_factory=list)
    status: Literal["registered", "generated", "derived", "review", "accepted", "rejected"] = "registered"

    @model_validator(mode="after")
    def generated_requires_recipe(self):
        if self.source_kind == "generated" and self.generation_recipe_id is None:
            raise ValueError("generated candidate requires generation_recipe_id")
        return self

class ProvenanceRecord(FrozenStrictModel):
    schema_version: str = "1.0"
    provenance_id: EntityId
    candidate_asset_id: EntityId
    approved_master_asset_id: EntityId
    source_kind: Literal["generated", "commissioned", "hand_drawn", "licensed"]
    dependency_graph: tuple[DependencyRef, ...]
    dimensions: tuple[int, int]
    reviewer: str
    review_timestamp: str
    final_master_sha256: Sha256
    rights_decision_id: EntityId
    rights_vector: RightsVector
    licence_evidence_refs: tuple[str, ...]

class ApprovedMasterAsset(FrozenStrictModel):
    schema_version: str = "1.0"
    asset_id: EntityId
    candidate_asset_id: EntityId
    review_status: Literal["approved"]
    source_file: str
    ink_file: str
    ir_file: str
    palette_file: str
    semantics: PanelSemantics
    provenance_id: EntityId
    rights_decision_id: EntityId
    final_master_sha256: Sha256
    created_at: str

class RuntimePanelAsset(FrozenStrictModel):
    schema_version: str = "1.0"
    asset_id: EntityId
    sha256: Sha256
    characters: tuple[EntityId, ...] = ()
    pose: tuple[str, ...] = ()
    action: tuple[str, ...] = ()
    expression: tuple[str, ...] = ()
    shot: str
    camera: CameraMetadata
    narrative_functions: tuple[str, ...]
    continuity: ContinuityMetadata
    style: StyleMetadata
    approved_master_sha256: Sha256
    provenance_receipt_id: EntityId
    rights_decision_id: EntityId
    packaging_version: str
    shipping_approved: Literal[True]
