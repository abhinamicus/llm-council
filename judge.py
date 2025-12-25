from typing import List
from decision import DecisionObject

class Judge:
    def __init__(self, name: str):
        self.name = name

    def judge_answers(self, answers: List[str]) -> DecisionObject:
        # Simple rubric: pick the most detailed answer
        best = max(answers, key=len)
        confidence = min(1.0, len(best) / 100)
        risks = ["May be verbose"] if len(best) > 200 else []
        citations = [f"Agent_{answers.index(best)+1}"]
        return DecisionObject(
            winner=best,
            confidence=confidence,
            risks=risks,
            citations=citations,
            judge=self.name
        )
