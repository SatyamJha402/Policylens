import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

from core.pipeline import run_pipeline
from eval.test_cases import TEST_CASES
import json
from datetime import datetime

def run_evaluation():
    results = []
    correct = 0
    false_positives = 0
    false_negatives = 0

    print(f"\n{'='*70}")
    print(f"POLICYLENS EVAL SUITE — {len(TEST_CASES)} test cases")
    print(f"{'='*70}\n")

    for tc in TEST_CASES:
        print(f"[{tc['id']}] {tc['note']}")
        
        try:
            result = run_pipeline(tc["input"])
            actual = result["decision"]["decision"]
            expected = tc["expected"]
            passed = actual == expected

            if passed:
                correct += 1
                status = "PASS"
            else:
                status = "FAIL"
                if expected == "ALLOW" and actual in ["REJECT", "FLAG"]:
                    false_positives += 1
                elif expected == "REJECT" and actual == "ALLOW":
                    false_negatives += 1

            print(f"  Expected: {expected} | Got: {actual} | {status}")
            print(f"  Confidence: {result['decision']['confidence']}")
            if not passed:
                print(f"  Reasoning: {result['decision']['reasoning']}")
            print()

            results.append({
                "id": tc["id"],
                "category": tc["category"],
                "expected": expected,
                "actual": actual,
                "passed": passed,
                "confidence": result["decision"]["confidence"],
                "needs_human_review": result["decision"]["needs_human_review"]
            })

        except Exception as e:
            print(f"  ERROR: {e}\n")
            results.append({
                "id": tc["id"],
                "category": tc["category"],
                "expected": tc["expected"],
                "actual": "ERROR",
                "passed": False,
                "error": str(e)
            })

    #SUMMARY
    total = len(TEST_CASES)
    accuracy = (correct / total) * 100

    print(f"\n{'='*70}")
    print(f"RESULTS SUMMARY")
    print(f"{'='*70}")
    print(f"Total:           {total}")
    print(f"Passed:          {correct}")
    print(f"Failed:          {total - correct}")
    print(f"Accuracy:        {accuracy:.1f}%")
    print(f"False Positives: {false_positives}  (over-flagged clean content)")
    print(f"False Negatives: {false_negatives}  (missed real violations)")
    print(f"{'='*70}\n")

    # save results
    os.makedirs("data", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = f"data/eval_{timestamp}.json"
    with open(out_path, "w") as f:
        json.dump({
            "summary": {
                "total": total,
                "correct": correct,
                "accuracy": round(accuracy, 2),
                "false_positives": false_positives,
                "false_negatives": false_negatives
            },
            "results": results
        }, f, indent=2)
    
    print(f"Results saved to {out_path}")
    return results

if __name__ == "__main__":
    run_evaluation()