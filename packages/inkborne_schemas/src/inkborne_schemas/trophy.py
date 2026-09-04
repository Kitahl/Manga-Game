from typing import Literal
from pydantic import Field, model_validator
from .base import EntityId, FrozenStrictModel, Sha256

class TrophyPageRef(FrozenStrictModel):
    index: int = Field(ge=1)
    path: str
    sha256: Sha256
    width: int = Field(gt=0)
    height: int = Field(gt=0)

class TrophyExportReceipt(FrozenStrictModel):
    schema_version: str = "1.0"
    status: Literal["PASS"] = "PASS"
    evidence_scope: Literal["PROJECT_CONTROLLED_CONTRACT_FIXTURE", "PRODUCTION_RUN"]
    run_id: EntityId
    run_ledger_path: str
    run_ledger_sha256: Sha256
    run_final_state_hash: Sha256
    title: str
    page_count: int = Field(gt=0)
    pages: tuple[TrophyPageRef, ...]
    cbz_path: str
    cbz_sha256: Sha256
    deterministic_archive: Literal[True] = True
    external_reader_evidence_present: bool = False

    @model_validator(mode="after")
    def valid(self):
        if self.page_count != len(self.pages):
            raise ValueError("page count mismatch")
        if self.evidence_scope == "PROJECT_CONTROLLED_CONTRACT_FIXTURE" and self.external_reader_evidence_present:
            raise ValueError("contract fixture cannot claim reader evidence")
        return self
