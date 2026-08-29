from enum import StrEnum
from typing import Any
from pydantic import Field, field_validator
from .base import EntityId, FrozenStrictModel, Sha256

class RunEventType(StrEnum):
    DRAFT_OFFER = "DRAFT_OFFER"
    DRAFT_PICK = "DRAFT_PICK"
    BEAT_RESOLVE = "BEAT_RESOLVE"
    PAGE_LAYOUT = "PAGE_LAYOUT"
    MUTATION = "MUTATION"

class RunEvent(FrozenStrictModel):
    sequence: int = Field(ge=0)
    event_type: RunEventType
    payload: dict[str, Any]

class RunLedger(FrozenStrictModel):
    schema_version: str = "1.0"
    run_id: EntityId
    content_catalog_version: str
    game_balance_version: str
    renderer_version: str
    root_seed: int = Field(ge=0)
    started_at: str
    events: tuple[RunEvent, ...] = ()
    final_state_hash: Sha256

    @field_validator("events")
    @classmethod
    def contiguous(cls, value):
        if [event.sequence for event in value] != list(range(len(value))):
            raise ValueError("run event sequence must be contiguous")
        return value
