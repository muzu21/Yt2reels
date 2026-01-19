from dataclasses import dataclass
from typing import List

HOOK_KEYWORDS = [
    "listen",
    "secret",
    "biggest mistake",
    "do this now",
    "here's the trick",
    "stop",
    "never",
]

EMOTION_KEYWORDS = ["amazing", "shocking", "unbelievable", "crazy", "insane", "wow"]

VALUE_KEYWORDS = ["tip", "hack", "strategy", "lesson", "rule", "step"]

CURIOSITY_KEYWORDS = ["why", "how", "what if", "imagine", "guess"]


@dataclass
class SegmentScore:
    start: float
    end: float
    text: str
    hook: float
    emotion: float
    energy: float
    value: float
    curiosity: float

    @property
    def total(self) -> float:
        return self.hook + self.emotion + self.energy + self.value + self.curiosity


def _keyword_score(text: str, keywords: List[str]) -> float:
    lowered = text.lower()
    return sum(1.0 for keyword in keywords if keyword in lowered)


def score_segment(text: str, energy: float) -> SegmentScore:
    hook = _keyword_score(text, HOOK_KEYWORDS) * 2.0
    emotion = _keyword_score(text, EMOTION_KEYWORDS) * 1.5
    value = _keyword_score(text, VALUE_KEYWORDS) * 1.3
    curiosity = _keyword_score(text, CURIOSITY_KEYWORDS) * 1.2
    return SegmentScore(
        start=0.0,
        end=0.0,
        text=text,
        hook=hook,
        emotion=emotion,
        energy=energy,
        value=value,
        curiosity=curiosity,
    )


def rank_segments(segments: List[SegmentScore], limit: int) -> List[SegmentScore]:
    ordered = sorted(segments, key=lambda s: s.total, reverse=True)
    return ordered[:limit]
