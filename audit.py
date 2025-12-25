import json
from datetime import datetime

class AuditLog:
    def __init__(self):
        self.events = []

    def log_event(self, event: str, data: dict):
        self.events.append({
            "timestamp": datetime.utcnow().isoformat(),
            "event": event,
            "data": data
        })

    def save(self, path: str = "audit_log.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.events, f, indent=2)
