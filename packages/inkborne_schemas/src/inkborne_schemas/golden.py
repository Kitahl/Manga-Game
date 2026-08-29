from typing import Literal
from pydantic import Field, model_validator
from .base import EntityId, FrozenStrictModel, Sha256, UnitFloat
from .game import StyleProfile

class GoldenRenderCase(FrozenStrictModel):
    profile_id: EntityId
    baseline_path: str
    baseline_sha256: Sha256
    observed_sha256: Sha256
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    max_channel_delta: int = Field(ge=0, le=255)
    mean_channel_delta: float = Field(ge=0.0)
    mismatch_pixel_fraction: UnitFloat
    passed: bool

class GodotGoldenCaseSpec(FrozenStrictModel):
    profile_id: EntityId
    baseline_path: str
    baseline_sha256: Sha256
    observed_filename: str
    profile: StyleProfile

class GodotGoldenContract(FrozenStrictModel):
    schema_version: str = "1.0"
    evidence_scope: Literal["GODOT_HEADLESS_RENDER_CONTRACT"] = "GODOT_HEADLESS_RENDER_CONTRACT"
    runtime_asset_id: EntityId
    runtime_panel_sha256: Sha256
    runtime_file_sha256: dict[str, Sha256]
    style_profiles_sha256: Sha256
    shader_path: str
    shader_sha256: Sha256
    runner_path: str
    runner_sha256: Sha256
    render_width: int = Field(gt=0)
    render_height: int = Field(gt=0)
    max_allowed_channel_delta: int = Field(ge=0, le=255)
    max_allowed_mismatch_fraction: UnitFloat
    cases: tuple[GodotGoldenCaseSpec, ...]

class GodotGoldenRenderReport(FrozenStrictModel):
    schema_version: str = "1.0"
    status: Literal["PASS", "FAIL"]
    evidence_scope: Literal["GODOT_4_7_HEADLESS_RENDER"] = "GODOT_4_7_HEADLESS_RENDER"
    renderer_id: EntityId = "godot-panel-shader"
    renderer_revision: str
    runtime_asset_id: EntityId
    contract_sha256: Sha256
    shader_sha256: Sha256
    runner_sha256: Sha256
    godot_version: str
    rendering_method: str
    baseline_bundle_sha256: Sha256
    case_count: int = Field(gt=0)
    max_allowed_channel_delta: int = Field(ge=0, le=255)
    max_allowed_mismatch_fraction: UnitFloat
    godot_runtime_executed: Literal[True] = True
    cases: tuple[GoldenRenderCase, ...]

    @model_validator(mode="after")
    def status_consistent(self):
        if self.case_count != len(self.cases):
            raise ValueError("golden case count mismatch")
        expected = "PASS" if all(case.passed for case in self.cases) else "FAIL"
        if self.status != expected:
            raise ValueError("golden status mismatch")
        return self
