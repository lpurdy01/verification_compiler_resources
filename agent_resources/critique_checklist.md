# Critique Checklist

Use this checklist to challenge an attempted Verification Compiler design.

## Scope

- Is the target actually verification, not validation?
- Is the system checking "built as specified" rather than "specified the right
  thing"?
- Is the code or artifact scope explicitly bounded?
- Are high-consequence claims routed to qualified human authority?

## Graph Soundness

- Are node types explicit?
- Are edge types explicit?
- Are requirements and code units identified with stable IDs?
- Are code, test, and source versions hashable?
- Are cycles rejected or refactored?
- Are orphan requirements and orphan code surfaced?

## VQP Quality

- Does each VQP contain the actual source evidence, not just citation labels?
- Does the query fit without truncation?
- If it does not fit, is it split by a declared decomposition rule?
- Are instructions and output contracts versioned?
- Can the same VQP be reproduced later?

## Evidence Records

- Are results immutable?
- Do records include reviewer identity, timestamp, code version, rationale, and
  evidence citations?
- Are model and human results stored in a comparable record structure?
- Are disagreements preserved instead of overwritten?
- Does human review take precedence where authority matters?

## Metrics

- Is VRM treated as evidence completeness/readiness, not safety?
- Are horizontal coverage and vertical evidence completeness separable?
- Are stale edges discounted or blocked?
- Is model suitability tracked separately from VRM?
- Are PPV and NPV tracked by `(Model_ID, Prompt_Version, Task_Type)`?

## Human Factors

- Does the human see the evidence before any LLM verdict?
- Are canary queries or equivalent attention checks planned?
- Are disagreement rates reportable?
- Is there a path to remove a model/prompt from a task if override rates spike?

## Red Flags

- "The AI certified it."
- "We pasted the repo into a chatbot."
- "The readiness score is high, so the system is safe."
- "We summarized the source evidence with an LLM and threw away the original."
- "We edited the review result after the code changed."
- "We do not need stable IDs yet."
