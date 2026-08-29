from pathlib import Path
from inkborne_schemas import CandidateAsset, ApprovedMasterAsset, RuntimePanelAsset, ProvenanceRecord, RunLedger, ContentCatalog, GodotGoldenRenderReport
from .io import write_json_atomic

SCHEMAS = {
    "candidate_asset.schema.json": CandidateAsset,
    "approved_master_asset.schema.json": ApprovedMasterAsset,
    "runtime_panel_asset.schema.json": RuntimePanelAsset,
    "provenance_record.schema.json": ProvenanceRecord,
    "run_ledger.schema.json": RunLedger,
    "content_catalog.schema.json": ContentCatalog,
    "godot_golden_render_report.schema.json": GodotGoldenRenderReport,
}

def export_schemas(destination: Path):
    destination.mkdir(parents=True, exist_ok=True)
    for filename, model in SCHEMAS.items():
        schema = model.model_json_schema()
        schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
        write_json_atomic(destination / filename, schema)
    return tuple(destination / filename for filename in SCHEMAS)
