from typing import List
import openai
from agent import Agent
from judge import Judge
from safety import SafetyGate
from audit import AuditLog
from decision import DecisionObject

# Main orchestrator for the LLM Council
class Council:
    def __init__(self, prompt: str):
        self.prompt = prompt
        self.agents = [Agent(f"Agent_{i+1}") for i in range(3)]
        self.judges = [Judge(f"Judge_{i+1}") for i in range(2)]
        self.safety = SafetyGate()
        self.audit = AuditLog()

    def run(self):
        self.audit.log_event("Council started", {"prompt": self.prompt})
        # 1. Agents generate answers
        answers = []
        for agent in self.agents:
            answer = agent.generate_answer(self.prompt)
            self.audit.log_event("Agent answer", {"agent": agent.name, "answer": answer})
            answers.append(answer)
        # 2. Judges compare answers
        decisions = []
        for judge in self.judges:
            decision = judge.judge_answers(answers)
            self.audit.log_event("Judge decision", {"judge": judge.name, "decision": decision.model_dump()})
            decisions.append(decision)
        # 3. Safety gating
        safe_decisions = [self.safety.filter(decision) for decision in decisions]
        # 4. Output structured Decision Object
        final_decision = DecisionObject.aggregate(safe_decisions)
        self.audit.log_event("Final decision", {"decision": final_decision.model_dump()})
        self.audit.save()
        return final_decision

if __name__ == "__main__":
    import sys
    prompt = sys.argv[1] if len(sys.argv) > 1 else "What is the meaning of life?"
    council = Council(prompt)
    result = council.run()
    print(result.model_dump_json(indent=2))
