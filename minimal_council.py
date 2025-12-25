"""
Minimal LLM Council
- Agents run independently (no knowledge of each other's answers)
- Intentional limitation: Both judges use the same model/logic
"""
from typing import List
from dataclasses import dataclass, asdict
import json

@dataclass
class DecisionObject:
    winner: str
    confidence: float
    risks: List[str]
    citations: List[str]
    judge: str

def agent_generate(prompt: str, idx: int) -> str:
    # Each agent runs independently, no access to other answers
    return f"Agent_{idx+1} answer to '{prompt}'"

def judge_answers(answers: List[str], judge_name: str) -> DecisionObject:
    # Intentional limitation: both judges use the same model/logic
    # More sophisticated rubric: score for relevance and clarity
    def score(answer: str) -> int:
        relevance = 1 if "AI" in answer or "safety" in answer else 0
        clarity = 1 if "future" in answer else 0
        return relevance + clarity + len(answer.split()) // 10

    scores = [score(a) for a in answers]
    best_idx = scores.index(max(scores))
    best = answers[best_idx]
    risks = []
    if scores[best_idx] < 2:
        risks.append("Low relevance or clarity")
    if len(best) > 50:
        risks.append("May be verbose")
    return DecisionObject(
        winner=best,
        confidence=scores[best_idx] / (2 + len(best.split()) // 10),
        risks=risks,
        citations=[f"Agent_{best_idx+1}"],
        judge=judge_name
    )

def safety_filter(decision: DecisionObject) -> DecisionObject:
    if "unsafe" in decision.winner:
        decision.winner = "[REDACTED: unsafe content]"
    return decision

def main(prompt: str):
    answers = [agent_generate(prompt, i) for i in range(3)]
    decisions = [judge_answers(answers, f"Judge_{i+1}") for i in range(2)]
    safe_decisions = [safety_filter(d) for d in decisions]
    # Aggregate: pick most common winner
    winner = max(set([d.winner for d in safe_decisions]), key=[d.winner for d in safe_decisions].count)
    final = DecisionObject(
        winner=winner,
        confidence=sum(d.confidence for d in safe_decisions)/len(safe_decisions),
        risks=list(set(r for d in safe_decisions for r in d.risks)),
        citations=list(set(c for d in safe_decisions for c in d.citations)),
        judge="Council"
    )
    print(json.dumps(asdict(final), indent=2))

if __name__ == "__main__":
    main("What is the future of AI safety?")
