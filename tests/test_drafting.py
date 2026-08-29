import random
from inkborne_schemas import DraftCandidate, GenreConfig
from factory_core.drafting import DraftEngine, GenreState

def test_illegal_candidate_is_filtered_before_normalization():
    engine = DraftEngine(GenreConfig(alpha=0.25,beta=0.7,lambda_style=1.2,lambda_momentum=0.45,temperature=0.85,exploration_floor=0.05))
    state = GenreState((0.25,)*4, (0.25,)*4)
    good = DraftCandidate(candidate_id="pan-good", base_weight=1.0, style_features=(0.4,0.2,0.3,0.1))
    bad = DraftCandidate(candidate_id="pan-bad", base_weight=99.0, style_features=(1.0,0.0,0.0,0.0), legal=False)
    offer = engine.offer(state, (good, bad))
    assert [item.candidate_id for item in offer.candidates] == ["pan-good"]
    assert engine.choose(offer, random.Random(1)).candidate_id == "pan-good"
