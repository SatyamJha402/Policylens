from pydantic import BaseModel
from typing import List, Optional

class PolicyDecision(BaseModel):
    decision: str    
    violations: List[str]
    confidence: float
    reasoning: str
    policy_refs: List[str]
    needs_human_review: bool

class ValidationResult(BaseModel):
    is_valid: bool
    issues: List[str]
    suggestion: Optional[str]