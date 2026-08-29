import math, random
from dataclasses import dataclass
from inkborne_schemas import DraftCandidate, GenreConfig, ScoreBreakdown

def _dot(left, right):
    if len(left) != len(right):
        raise ValueError("vector dimension mismatch")
    return sum(a * b for a, b in zip(left, right, strict=True))

def _normalize(values):
    clipped = tuple(max(0.0, float(value)) for value in values)
    total = sum(clipped)
    return tuple(value / total for value in clipped) if total else tuple(1.0 / len(clipped) for _ in clipped)

@dataclass(frozen=True)
class GenreState:
    vector: tuple[float, ...]
    momentum: tuple[float, ...]

    def update(self, features, config: GenreConfig):
        momentum = tuple(config.beta * old + (1.0 - config.beta) * feature for old, feature in zip(self.momentum, features, strict=True))
        vector = _normalize(tuple((1.0 - config.alpha) * old + config.alpha * new for old, new in zip(self.vector, momentum, strict=True)))
        return GenreState(vector, momentum)

@dataclass(frozen=True)
class DraftOffer:
    candidates: tuple[DraftCandidate, ...]
    breakdowns: tuple[ScoreBreakdown, ...]
    probabilities: tuple[float, ...]

class DraftEngine:
    def __init__(self, config: GenreConfig):
        self.config = config

    def score(self, state: GenreState, candidate: DraftCandidate):
        style_term = self.config.lambda_style * _dot(state.vector, candidate.style_features)
        momentum_term = self.config.lambda_momentum * _dot(state.momentum, candidate.style_features)
        total = candidate.base_weight + style_term + momentum_term + candidate.grammar_bonus - candidate.repetition_penalty
        return ScoreBreakdown(candidate_id=candidate.candidate_id, base_weight=candidate.base_weight, style_term=style_term, momentum_term=momentum_term, grammar_bonus=candidate.grammar_bonus, repetition_penalty=candidate.repetition_penalty, total=total)

    def offer(self, state: GenreState, candidates):
        legal = tuple(candidate for candidate in candidates if candidate.legal)
        if not legal:
            raise ValueError("no legal candidates")
        breakdowns = tuple(self.score(state, candidate) for candidate in legal)
        scaled = [item.total / self.config.temperature for item in breakdowns]
        maximum = max(scaled)
        weights = [math.exp(value - maximum) for value in scaled]
        probabilities = [weight / sum(weights) for weight in weights]
        floor = self.config.exploration_floor
        if floor * len(probabilities) >= 1.0:
            raise ValueError("exploration floor is too large")
        residual = 1.0 - floor * len(probabilities)
        probabilities = [floor + residual * probability for probability in probabilities]
        return DraftOffer(legal, breakdowns, tuple(probabilities))

    def choose(self, offer: DraftOffer, rng: random.Random):
        draw = rng.random()
        cumulative = 0.0
        for candidate, probability in zip(offer.candidates, offer.probabilities, strict=True):
            cumulative += probability
            if draw <= cumulative:
                return candidate
        return offer.candidates[-1]
