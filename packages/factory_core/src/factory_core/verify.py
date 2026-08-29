from pathlib import Path
from inkborne_schemas import RunLedger
from .catalog import AssetCatalog
from .golden import DEFAULT_GODOT_CONTRACT, prepare_godot_golden_contract
from .io import read_json
from .ledger import verify_ledger
from .schema_export import SCHEMAS

def verify_repository(repo: Path):
    repo = repo.resolve()
    catalog = AssetCatalog.load(repo / "apps/game/content")
    asset_ids = catalog.panel_ids()
    for asset_id in asset_ids:
        catalog.load_panel(asset_id, verify_hash=True)
    ledger = RunLedger.model_validate(read_json(repo / "artifacts/validation/run_ledger.manual.json"))
    verify_ledger(ledger)
    contract_path = repo / DEFAULT_GODOT_CONTRACT
    if not contract_path.exists():
        prepare_godot_golden_contract(repo)
    receipt = contract_path.parent / "execution_receipt.json"
    return {
        "status":"PASS",
        "schema_count":len(SCHEMAS),
        "runtime_panel_count":len(asset_ids),
        "godot_golden_harness_implemented":(repo/"apps/game/tests/golden_render.gd").exists(),
        "godot_golden_runtime_executed":receipt.exists(),
        "godot_runtime_executions":1 if receipt.exists() else 0,
    }
