from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os, json, re

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.1,
    api_key=os.getenv("GROQ_API_KEY")
)

DECISION_PROMPT = ChatPromptTemplate.from_template("""
You are a strict content moderation agent. Evaluate the user content against the retrieved policies below.

USER CONTENT:
{content}

RETRIEVED POLICIES:
{policies}

Your job:
- Decide: ALLOW, FLAG, or REJECT
- ALLOW:  no policy violation found, content is clearly fine
- FLAG:   ambiguous, borderline, or context-dependent — needs human judgment
- REJECT: clear, unambiguous policy violation with high confidence

When in doubt between FLAG and REJECT, choose FLAG.

Respond ONLY with a valid JSON object. No explanation outside JSON.

{{
  "decision": "ALLOW" | "FLAG" | "REJECT",
  "violations": ["Policy Name if violated, else empty list"],
  "confidence": 0.0 to 1.0,
  "reasoning": "your reasoning here",
  "policy_refs": ["policy_id if violated, else empty list"]
}}
""")

VALIDATOR_PROMPT = ChatPromptTemplate.from_template("""
You are a decision validator. Your job is to catch REAL errors only.

USER CONTENT:
{content}

RETRIEVED POLICIES:
{policies}

DECISION MADE:
{decision}

Mark is_valid as FALSE only if:
1. The final decision (ALLOW/FLAG/REJECT) is clearly WRONG given the content
2. A policy_ref is cited that does not exist in the retrieved policies at all
3. The reasoning completely contradicts the decision

Do NOT fail for:
- Content that could "potentially" or "might" violate a policy
- Promotional content that isn't clearly spam (single posts are not spam)
- Speculative future violations
- Confidence being 1.0
- Minor wording issues in reasoning
- Speculative "could potentially" violations
- Wanting more nuance or detail

Be strict about real errors. Be lenient about style.

Respond ONLY with a valid JSON object.

{{
  "is_valid": true or false,
  "issues": ["only real errors, empty list if none"],
  "suggestion": "how to fix it, or null if valid"
}}
""")


def run_decision_agent(content: str, policies: list) -> dict:
    policy_text = "\n\n".join([doc.page_content for doc in policies])
    
    chain = DECISION_PROMPT | llm
    response = chain.invoke({
        "content": content,
        "policies": policy_text
    })
    
    raw = response.content.strip()
    # strip markdown code blocks if model wraps in them
    raw = re.sub(r"```json|```", "", raw).strip()
    return json.loads(raw)


def run_validator_agent(content: str, decision: dict, policies: list) -> dict:
    policy_text = "\n\n".join([doc.page_content for doc in policies])
    
    chain = VALIDATOR_PROMPT | llm
    response = chain.invoke({
        "content": content,
        "decision": json.dumps(decision, indent=2),
        "policies": policy_text      # add this
    })
    
    raw = response.content.strip()
    raw = re.sub(r"```json|```", "", raw).strip()
    return json.loads(raw)