from dataclasses import dataclass, field
from inkborne_schemas import RunEvent, RunEventType, RunLedger
from .errors import HashMismatchError
from .hashing import canonical_json_bytes, sha256_bytes

def _payload(builder):
    return {"schema_version":builder.schema_version,"run_id":builder.run_id,"content_catalog_version":builder.content_catalog_version,"game_balance_version":builder.game_balance_version,"renderer_version":builder.renderer_version,"root_seed":builder.root_seed,"started_at":builder.started_at,"events":[event.model_dump(mode="json") for event in builder._events]}

@dataclass
class LedgerBuilder:
    run_id: str
    content_catalog_version: str
    game_balance_version: str
    renderer_version: str
    root_seed: int
    started_at: str
    schema_version: str = "1.0"
    _events: list[RunEvent] = field(default_factory=list)

    def append(self, event_type: RunEventType, payload: dict):
        event = RunEvent(sequence=len(self._events), event_type=event_type, payload=payload)
        self._events.append(event)
        return event

    def build(self):
        payload = _payload(self)
        digest = sha256_bytes(canonical_json_bytes(payload))
        return RunLedger(**payload, final_state_hash=digest)

def verify_ledger(ledger: RunLedger):
    payload = {"schema_version":ledger.schema_version,"run_id":ledger.run_id,"content_catalog_version":ledger.content_catalog_version,"game_balance_version":ledger.game_balance_version,"renderer_version":ledger.renderer_version,"root_seed":ledger.root_seed,"started_at":ledger.started_at,"events":[event.model_dump(mode="json") for event in ledger.events]}
    actual = sha256_bytes(canonical_json_bytes(payload))
    if actual != ledger.final_state_hash:
        raise HashMismatchError("RunLedger hash mismatch")
