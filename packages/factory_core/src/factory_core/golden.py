from pathlib import Path
import numpy as np
from PIL import Image
from inkborne_schemas import GodotGoldenContract, GodotGoldenRenderReport, GoldenRenderCase
from .catalog import AssetCatalog
from .hashing import hash_named_blobs, sha256_file, sha256_image_pixels
from .io import read_json, write_json_atomic
from .reference_renderer import load_style_profiles

DEFAULT_GOLDEN_ROOT = "tests/goldens/python_reference/pan-manual-001"
DEFAULT_GODOT_CONTRACT = "artifacts/validation/godot_golden/contract.json"
SHADER = "apps/game/shaders/panel_material.gdshader"
RUNNER = "apps/game/tests/golden_render.gd"

def _runtime(repo: Path, asset_id: str):
    catalog = AssetCatalog.load(repo / "apps/game/content")
    panel = catalog.load_panel(asset_id)
    directory = repo / "apps/game/content" / catalog.by_id[asset_id].path
    hashes = {name: sha256_file(directory / name) for name in ["ink.png", "ir.png", "palette.png", "meta.json"]}
    return panel, directory, hashes

def prepare_godot_golden_contract(repo: Path, asset_id: str = "pan-manual-001"):
    repo = repo.resolve()
    panel, directory, runtime_hashes = _runtime(repo, asset_id)
    profiles = load_style_profiles(repo / "config/style_profiles.yaml")
    expected = read_json(repo / "tests/goldens/expected.json")
    cases = []
    for profile in profiles:
        baseline = repo / DEFAULT_GOLDEN_ROOT / f"{profile.profile_id}.png"
        baseline_hash = sha256_image_pixels(baseline)
        if expected.get(profile.profile_id) != baseline_hash:
            raise ValueError(f"golden baseline hash changed: {profile.profile_id}")
        cases.append({"profile_id":profile.profile_id,"baseline_path":baseline.relative_to(repo).as_posix(),"baseline_sha256":baseline_hash,"observed_filename":f"{profile.profile_id}.png","profile":profile.model_dump(mode="json")})
    with Image.open(directory / "ink.png") as image:
        width, height = image.size
    contract = GodotGoldenContract(runtime_asset_id=asset_id,runtime_panel_sha256=panel.sha256,runtime_file_sha256=runtime_hashes,style_profiles_sha256=sha256_file(repo/"config/style_profiles.yaml"),shader_path=SHADER,shader_sha256=sha256_file(repo/SHADER),runner_path=RUNNER,runner_sha256=sha256_file(repo/RUNNER),render_width=width,render_height=height,max_allowed_channel_delta=16,max_allowed_mismatch_fraction=0.02,cases=tuple(cases))
    output = repo / DEFAULT_GODOT_CONTRACT
    write_json_atomic(output, contract.model_dump(mode="json"))
    return {"status":"PASS","case_count":len(cases),"contract_sha256":sha256_file(output),"godot_runtime_executed":False}

def _compare(baseline: Path, observed: Path, threshold: int):
    with Image.open(baseline).convert("RGB") as left, Image.open(observed).convert("RGB") as right:
        if left.size != right.size:
            raise ValueError("golden image dimensions differ")
        a = np.asarray(left, dtype=np.int16)
        b = np.asarray(right, dtype=np.int16)
        delta = np.abs(a-b)
        return int(delta.max()), float(delta.mean()), float(np.any(delta > threshold, axis=2).mean()), left.size

def check_godot_goldens(repo: Path):
    repo = repo.resolve()
    contract_path = repo / DEFAULT_GODOT_CONTRACT
    contract = GodotGoldenContract.model_validate(read_json(contract_path))
    receipt_path = contract_path.parent / "execution_receipt.json"
    if not receipt_path.exists():
        raise ValueError("Godot golden execution receipt is missing; Godot was not observed")
    receipt = read_json(receipt_path)
    if receipt.get("godot_runtime_executed") is not True or receipt.get("contract_sha256") != sha256_file(contract_path):
        raise ValueError("invalid Godot execution receipt")
    version = receipt.get("engine_version", {})
    if version.get("major") != 4 or version.get("minor") != 7:
        raise ValueError("Godot 4.7 execution required")
    rows = {row["profile_id"]: row for row in receipt["observed"]}
    cases = []
    baseline_blobs = {}
    for spec in contract.cases:
        baseline = repo / spec.baseline_path
        observed = repo / rows[spec.profile_id]["path"]
        observed_file_hash = sha256_file(observed)
        if rows[spec.profile_id]["sha256"] != observed_file_hash:
            raise ValueError("observed Godot image hash mismatch")
        observed_pixel_hash = sha256_image_pixels(observed)
        maximum, mean, fraction, size = _compare(baseline, observed, contract.max_allowed_channel_delta)
        passed = maximum <= contract.max_allowed_channel_delta and fraction <= contract.max_allowed_mismatch_fraction
        cases.append(GoldenRenderCase(profile_id=spec.profile_id,baseline_path=spec.baseline_path,baseline_sha256=spec.baseline_sha256,observed_sha256=observed_pixel_hash,width=size[0],height=size[1],max_channel_delta=maximum,mean_channel_delta=mean,mismatch_pixel_fraction=fraction,passed=passed))
        baseline_blobs[spec.profile_id] = baseline.read_bytes()
    report = GodotGoldenRenderReport(status="PASS" if all(case.passed for case in cases) else "FAIL",renderer_revision="1.0.0",runtime_asset_id=contract.runtime_asset_id,contract_sha256=sha256_file(contract_path),shader_sha256=contract.shader_sha256,runner_sha256=contract.runner_sha256,godot_version=version.get("string","4.7"),rendering_method=receipt.get("rendering_method","unknown"),baseline_bundle_sha256=hash_named_blobs(baseline_blobs),case_count=len(cases),max_allowed_channel_delta=contract.max_allowed_channel_delta,max_allowed_mismatch_fraction=contract.max_allowed_mismatch_fraction,cases=tuple(cases))
    write_json_atomic(contract_path.parent / "report.json", report.model_dump(mode="json"))
    return report
