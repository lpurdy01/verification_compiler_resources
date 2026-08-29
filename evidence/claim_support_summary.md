# Claim Support Summary

This is the fast version of the claim map. The full table is in
`source_to_claim_matrix.md`.

## So What?

The whitepaper is not meant to be "an interesting idea with vibes." Its major
claims are backed by a traceability table connecting claims to source families:
safety-critical standards, NASA/FAA guidance, requirements-engineering research,
LLM evaluation work, formal decomposition precedent, and automation-bias
research.

## Main Claim Families

| Claim Family | Support Used | Why It Matters |
|---|---|---|
| Safety-critical verification depends on traceability | Rierson, NASA Jacklin, NASA-STD-8739.8B | Grounds the artifact-graph idea in existing assurance practice |
| Verification is broader than test execution | Rierson, FAA AC 20-115D, NASA requirements | Supports evidence packages that include review, analysis, tests, and results |
| Bounded decomposition is useful | Reinpold, Khot, assume-guarantee literature | Supports splitting verification into reviewable packages rather than dumping a whole repo into a model |
| LLM capability is task-specific | MMLU-Pro, code benchmark differences, overcorrection paper | Supports per-task suitability instead of global trust in a model |
| LLM review has known failure modes | Requirement-conformance overcorrection, context/reasoning-focus issues | Supports human escalation and structured uncertainty |
| Human review can be biased by automation | Mosier and Skitka NASA work | Supports evidence-first human review and disagreement tracking |
| Regulators are actively engaging with AI | FAA, EASA, ED-324/ARP6983 context | Shows the question is live, while preserving the distinction between AI in a product and AI as a development aid |

## Important Caveats

- Some sources are public summaries or secondary references because core
  standards such as DO-178C, ISO 26262, IEC 62443, and AS9100 are licensed.
- The traceability matrix includes counterargument and context sources, not only
  positive support.
- A `candidate` row means the source was used in the Stage 1 research trail; it
  should not be read as a final legal or certification-grade citation status.
- Retired rows are preserved only to show source decisions that were made during
  the research process.

## Best Next Read

Read `source_to_claim_matrix.md` when you want the exact source-to-claim links.
Read `bibliography.md` when you want the source families without the full matrix.

