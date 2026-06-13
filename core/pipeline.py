from core.retriever import get_retriever
from core.agents import run_decision_agent, run_validator_agent
from core.logger import log_decision

CONFIDENCE_THRESHOLD = 0.75
MAX_RETRIES = 2

def run_pipeline(content: str) -> dict:
    retriever = get_retriever(k=3)
    policies = retriever.invoke(content)

    attempt = 0
    decision = None
    validation = None

    while attempt < MAX_RETRIES:
        attempt += 1
        print(f"\n[Attempt {attempt}] Running decision agent...")
        decision = run_decision_agent(content, policies)
        print(f"Decision: {decision['decision']} | Confidence: {decision['confidence']}")

        print(f"[Attempt {attempt}] Running validator agent...")
        validation = run_validator_agent(content, decision, policies)
        print(f"Valid: {validation['is_valid']} | Issues: {validation['issues']}")

        if validation["is_valid"]:
            print("Validation passed.")
            break
        else:
            print(f"Validation failed. Retrying... Reason: {validation['issues']}")

    decision["needs_human_review"] = decision["confidence"] < CONFIDENCE_THRESHOLD

    # log every decision automatically
    log_decision(content, decision)

    return {
        "decision": decision,
        "validation": validation,
        "policies_retrieved": [doc.page_content[:80] for doc in policies]
    }

def apply_override(content: str, original_decision: dict, 
                   human_decision: str, reason: str) -> dict:
    override = {
        "decision": human_decision,
        "reason": reason,
        "timestamp": __import__("datetime").datetime.now().isoformat()
    }
    
    log_decision(content, original_decision, override=override)
    
    print(f"Override logged: {original_decision['decision']} → {human_decision}")
    return override