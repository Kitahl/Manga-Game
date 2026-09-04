from __future__ import annotations
from pathlib import Path
import shutil
import numpy as np
from PIL import Image, ImageDraw
from inkborne_schemas import (
    ApprovedMasterAsset, CameraMetadata, CatalogPanel, ContentCatalog,
    ContinuityMetadata, DependencyRef, LineageEvidence, PanelSemantics,
    ProvenanceRecord, RightsVector, RunEventType, StyleMetadata,
)
from .hashing import hash_file_manifest, sha256_image_pixels
from .io import write_json_atomic
from .ledger import LedgerBuilder
from .reference_renderer import load_style_profiles, render_runtime_panel

FIXED_TIME = "2026-08-28T00:00:00Z"
ASSET_ID = "pan-manual-001"
COMPONENT_HASH = "f7d497a70b1cb5fc75a4c6cc4fb222f21af32e9e9a9e544d94664541f1f650f9"

def build(repo: Path, clean: bool = False) -> dict[str, object]:
    repo = repo.resolve()
    master_dir = repo / "factory_storage/approved_masters" / ASSET_ID
    runtime_dir = repo / "apps/game/content/panels" / ASSET_ID
    if clean:
        shutil.rmtree(master_dir, ignore_errors=True)
        shutil.rmtree(runtime_dir, ignore_errors=True)
        shutil.rmtree(repo / "tests/goldens/python_reference", ignore_errors=True)
        shutil.rmtree(repo / "artifacts/validation", ignore_errors=True)
    master_dir.mkdir(parents=True, exist_ok=True)

    width, height = 256, 384
    source = Image.new("RGB", (width, height), (225, 232, 247))
    draw = ImageDraw.Draw(source)
    draw.rectangle((0, 250, width, height), fill=(58, 65, 78))
    draw.ellipse((165, 35, 230, 100), fill=(255, 237, 175))
    draw.ellipse((110, 190, 150, 230), fill=(32, 34, 43))
    draw.rectangle((100, 225, 160, 335), fill=(39, 42, 51))
    source.save(master_dir / "source.png")

    ink = Image.new("L", (width, height), 0)
    ink_draw = ImageDraw.Draw(ink)
    ink_draw.line((0, 270, width, 270), fill=255, width=6)
    ink_draw.ellipse((110, 190, 150, 230), outline=255, width=3)
    ink_draw.rectangle((100, 225, 160, 335), outline=255, width=4)
    ink.save(master_dir / "ink.png")

    shade = np.zeros((height, width), dtype=np.uint8)
    shade[:250, :] = np.linspace(40, 120, 250, dtype=np.uint8)[:, None]
    shade[250:, :] = 190
    region = np.zeros((height, width), dtype=np.uint8)
    region[:250, :] = 1
    region[250:, :] = 2
    material = region.copy()
    exclusion = np.zeros((height, width), dtype=np.uint8)
    Image.fromarray(np.stack([shade, region, material, exclusion], axis=-1), "RGBA").save(master_dir / "ir.png")
    palette = np.zeros((1, 256, 4), dtype=np.uint8)
    palette[..., 3] = 255
    palette[0, 0, :3] = (255, 255, 255)
    palette[0, 1, :3] = (95, 125, 188)
    palette[0, 2, :3] = (56, 64, 76)
    Image.fromarray(palette, "RGBA").save(master_dir / "palette.png")

    semantics = PanelSemantics(
        characters=("char-aya",), pose=("standing",), action=("look-back",), expression=("uneasy",),
        shot="medium", camera=CameraMetadata(angle="eye-level", direction="front-left"),
        narrative_functions=("reaction", "establish"),
        continuity=ContinuityMetadata(location=("school-rooftop",), time=("evening",), produces=("aya-alert",)),
        style=StyleMetadata(vector=(0.42, 0.18, 0.31, 0.09), confidence=1.0, human_rated=True),
    )
    dependency = DependencyRef(component_id="fixture-manual-tool", revision="1.0.0", sha256=COMPONENT_HASH, factory_only=True)
    rights = RightsVector(code_commercial_use=True, weights_commercial_use=True, train_or_modify=True, output_commercial_use=True, redistribute=True, ship_rights=False, lineage_evidence=LineageEvidence.REVIEWED)
    placeholder = "0" * 64
    master_payload = ApprovedMasterAsset(
        asset_id=ASSET_ID, candidate_asset_id="cand-manual-001", review_status="approved",
        source_file="source.png", ink_file="ink.png", ir_file="ir.png", palette_file="palette.png",
        semantics=semantics, provenance_id="prov-manual-001", rights_decision_id="rights-manual-001",
        final_master_sha256=placeholder, created_at=FIXED_TIME,
    ).model_dump(mode="json")
    provenance_payload = ProvenanceRecord(
        provenance_id="prov-manual-001", candidate_asset_id="cand-manual-001", approved_master_asset_id=ASSET_ID,
        source_kind="hand_drawn", dependency_graph=(dependency,), dimensions=(width, height), reviewer="session-fixture",
        review_timestamp=FIXED_TIME, final_master_sha256=placeholder, rights_decision_id="rights-manual-001",
        rights_vector=rights, licence_evidence_refs=("config/licenses.yaml#fixture-manual-tool",),
    ).model_dump(mode="json")
    master_hash = hash_file_manifest(
        {"source.png":master_dir/"source.png", "ink.png":master_dir/"ink.png", "ir.png":master_dir/"ir.png", "palette.png":master_dir/"palette.png"},
        {"master": {**master_payload, "final_master_sha256": None}, "provenance": {**provenance_payload, "final_master_sha256": None}},
    )
    master_payload["final_master_sha256"] = master_hash
    provenance_payload["final_master_sha256"] = master_hash
    write_json_atomic(master_dir / "master.json", master_payload)
    write_json_atomic(master_dir / "provenance.json", provenance_payload)

    runtime_dir.mkdir(parents=True, exist_ok=True)
    for filename in ("ink.png", "ir.png", "palette.png"):
        shutil.copy2(master_dir / filename, runtime_dir / filename)
    runtime_meta = {
        "schema_version":"1.0", "asset_id":ASSET_ID, "characters":["char-aya"], "pose":["standing"],
        "action":["look-back"], "expression":["uneasy"], "shot":"medium",
        "camera":{"angle":"eye-level", "direction":"front-left"}, "narrative_functions":["reaction", "establish"],
        "continuity": semantics.continuity.model_dump(mode="json"), "style": semantics.style.model_dump(mode="json"),
        "approved_master_sha256": master_hash, "provenance_receipt_id":"prov-manual-001",
        "rights_decision_id":"rights-manual-001", "packaging_version":"1.0", "shipping_approved":True,
    }
    runtime_hash = hash_file_manifest({"ink.png":runtime_dir/"ink.png", "ir.png":runtime_dir/"ir.png", "palette.png":runtime_dir/"palette.png"}, runtime_meta)
    runtime_meta["sha256"] = runtime_hash
    write_json_atomic(runtime_dir / "meta.json", runtime_meta)
    catalog = ContentCatalog(catalog_version="catalog-demo-001", generated_at=FIXED_TIME, panels=(CatalogPanel(asset_id=ASSET_ID, path=f"panels/{ASSET_ID}", sha256=runtime_hash, approved_master_sha256=master_hash, provenance_receipt_id="prov-manual-001", rights_decision_id="rights-manual-001"),))
    write_json_atomic(repo / "apps/game/content/catalog.json", catalog.model_dump(mode="json"))

    golden_hashes = {}
    for profile in load_style_profiles(repo / "config/style_profiles.yaml"):
        output = repo / "tests/goldens/python_reference" / ASSET_ID / f"{profile.profile_id}.png"
        render_runtime_panel(runtime_dir, profile, output)
        golden_hashes[profile.profile_id] = sha256_image_pixels(output)
    expected_path = repo / "tests/goldens/expected.json"
    if expected_path.exists():
        import json
        expected = json.loads(expected_path.read_text())
        if expected != golden_hashes:
            raise ValueError("project-controlled golden hashes changed")

    ledger_builder = LedgerBuilder("run-manual-001", "catalog-demo-001", "0.1.0", "python-reference-renderer@1.0", 20260828, FIXED_TIME)
    ledger_builder.append(RunEventType.DRAFT_PICK, {"candidate_id":ASSET_ID, "genre_before":[0.25]*4, "genre_after":[0.25]*4, "momentum_after":[0.25]*4})
    ledger = ledger_builder.build()
    write_json_atomic(repo / "artifacts/validation/run_ledger.manual.json", ledger.model_dump(mode="json"))
    return {"status":"PASS", "approved_master_sha256":master_hash, "runtime_panel_sha256":runtime_hash, "golden_hashes":golden_hashes, "golden_identity":"decoded-rgb-pixels", "run_ledger_final_state_hash":ledger.final_state_hash}
