from pydantic import Field, field_validator
from .base import EntityId, FrozenStrictModel, Sha256

class CatalogPanel(FrozenStrictModel):
    asset_id: EntityId
    path: str
    sha256: Sha256
    approved_master_sha256: Sha256
    provenance_receipt_id: EntityId
    rights_decision_id: EntityId

class ContentCatalog(FrozenStrictModel):
    schema_version: str = "1.0"
    catalog_version: str
    generated_at: str
    panels: tuple[CatalogPanel, ...] = Field(default_factory=tuple)

    @field_validator("panels")
    @classmethod
    def unique_ids(cls, value):
        ids = [item.asset_id for item in value]
        if len(ids) != len(set(ids)):
            raise ValueError("catalog asset IDs must be unique")
        return value
