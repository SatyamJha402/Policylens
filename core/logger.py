import json
import os
from datetime import datetime

LOG_PATH = "data/audit_log.jsonl"

def log_decision(content: str, decision: dict, override: dict = None):
    os.makedirs("data", exist_ok=True)
    
    entry = {
        "timestamp": datetime.now().isoformat(),
        "content": content,
        "decision": decision,
        "override": override,        # None if no human override
        "final_decision": override["decision"] if override else decision["decision"]
    }
    
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")
    
    return entry

def get_logs(limit: int = 50) -> list:
    if not os.path.exists(LOG_PATH):
        return []
    
    logs = []
    with open(LOG_PATH, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                logs.append(json.loads(line))
    
    return logs[-limit:]

def get_override_stats() -> dict:
    logs = get_logs(limit=1000)
    
    total = len(logs)
    overridden = sum(1 for l in logs if l["override"] is not None)
    
    override_directions = {"ALLOW": 0, "FLAG": 0, "REJECT": 0}
    for l in logs:
        if l["override"]:
            override_directions[l["override"]["decision"]] += 1
    
    return {
        "total_decisions": total,
        "total_overridden": overridden,
        "override_rate": round((overridden / total * 100), 1) if total > 0 else 0,
        "override_directions": override_directions
    }