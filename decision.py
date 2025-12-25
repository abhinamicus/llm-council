from typing import List, Optional
from pydantic import BaseModel

class DecisionObject(BaseModel):
    winner: str
    confidence: float
    risks: List[str]
    citations: List[str]
    judge: Optional[str] = None

    @staticmethod
    def aggregate(decisions: List["DecisionObject"]) -> "DecisionObject":
        # Aggregate by majority vote, average confidence, union risks/citations
        winner = max(set([d.winner for d in decisions]), key=[d.winner for d in decisions].count)
        confidence = sum(d.confidence for d in decisions) / len(decisions)
        risks = list(set(r for d in decisions for r in d.risks))
        citations = list(set(c for d in decisions for c in d.citations))
        return DecisionObject(
            winner=winner,
            confidence=confidence,
            risks=risks,
            citations=citations,
            judge="Council"
        )
