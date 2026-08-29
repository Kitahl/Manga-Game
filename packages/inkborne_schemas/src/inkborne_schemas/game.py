from pydantic import Field
from .base import EntityId, FrozenStrictModel, UnitFloat

class StyleProfile(FrozenStrictModel):
    profile_id: EntityId
    ink_gain: float = Field(ge=0.0)
    black_threshold: UnitFloat
    tone_frequency: float = Field(gt=0.0)
    tone_angle: float
    tone_softness: UnitFloat
    hatch_mix: UnitFloat
    solid_black_mix: UnitFloat
    colour_mix: UnitFloat
    saturation: float = Field(ge=0.0)
    contrast: float = Field(gt=0.0)
    border_weight: float = Field(ge=0.0)
    deformation_amount: UnitFloat
    material_overrides: dict[str, dict[str, float]] = Field(default_factory=dict)

class GenreConfig(FrozenStrictModel):
    alpha: UnitFloat
    beta: UnitFloat
    lambda_style: float
    lambda_momentum: float
    temperature: float = Field(gt=0.0)
    exploration_floor: UnitFloat

class DraftCandidate(FrozenStrictModel):
    candidate_id: EntityId
    base_weight: float
    style_features: tuple[UnitFloat, ...]
    grammar_bonus: float = 0.0
    repetition_penalty: float = Field(default=0.0, ge=0.0)
    legal: bool = True

class ScoreBreakdown(FrozenStrictModel):
    candidate_id: EntityId
    base_weight: float
    style_term: float
    momentum_term: float
    grammar_bonus: float
    repetition_penalty: float
    total: float
