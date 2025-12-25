from typing import Any

class SafetyGate:
    def filter(self, decision_obj: Any) -> Any:
        # Placeholder: block if unsafe content detected
        # Replace with real safety checks (e.g., OpenAI moderation, regex, etc.)
        if hasattr(decision_obj, 'winner') and "fuck" in decision_obj.winner.lower():
            decision_obj.winner = "[REDACTED: unsafe content]"
        return decision_obj
