from dotenv import load_dotenv
load_dotenv()

from core.pipeline import run_pipeline, apply_override
from core.logger import get_logs, get_override_stats
import json

# run a decision
content = "This politician is destroying the country. Someone should stop him."
result = run_pipeline(content)

print("\nDECISION:")
print(json.dumps(result["decision"], indent=2))

# simulate human override
if result["decision"]["needs_human_review"] or True:  # force it for testing
    print("\nHuman override: changing to FLAG")
    apply_override(
        content=content,
        original_decision=result["decision"],
        human_decision="FLAG",
        reason="Ambiguous political statement, not a clear threat"
    )

# check audit log
print("\nAUDIT LOG (last 3 entries):")
for entry in get_logs(limit=3):
    print(f"  [{entry['timestamp']}]")
    print(f"  Content: {entry['content'][:50]}...")
    print(f"  System: {entry['decision']['decision']} → Final: {entry['final_decision']}")
    if entry['override']:
        print(f"  Override reason: {entry['override']['reason']}")
    print()

# stats
print("OVERRIDE STATS:")
print(json.dumps(get_override_stats(), indent=2))