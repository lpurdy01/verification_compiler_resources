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
| LLM capability is task-specific | MMLU-Pro (Wang et al.), Anthropic's Oct 2024 model card addendum (HumanEval against SWE-bench Verified), overcorrection paper | Supports per-task suitability instead of global trust in a model |
| LLM review has known failure modes | Requirement-conformance overcorrection, context/reasoning-focus issues | Supports human escalation and structured uncertainty |
| Human review can be biased by automation | Mosier et al. 1996–1997 (accountability); Skitka 1998 and Mosier et al. 1998 (display prompts to verify had no effect) | Supports canary queries; evidence-first review goes further than anything that research tested, so it is a design choice for Stage 2 to test |
| Regulators are actively engaging with AI | FAA and EASA roadmaps; EASA NPA 2025-07 (a proposal: AI-based verification tools at TQL-5); ED-324/ARP6983 (a draft) | Shows the question is live, while preserving the distinction between AI in a product and AI as a development aid |
| Whether DO-330 applies to a model depends on its use | Liu et al. 2025 (DO-178C 12.2 test; TQL-5 for ML tools run deterministically); EASA NPA 2025-07 | The paper qualifies its deterministic core and keeps a person verifying every model output, so it does not claim to qualify a model |
| Models can write proofs a checker accepts; people then review specifications | Lucas et al. 2026, Kohli and Chaudhuri 2026, Lavaee and Philipose 2026; DO-333's formalization objective (Cofer and Miller 2014) | A second use of models the paper does not take; the reviewed item moves from code to specification, which DO-333 already names as an objective |

## Important Caveats

- Some sources are public summaries or secondary references because core
  standards such as DO-178C, ISO 26262, IEC 62443, and AS9100 are licensed.
- The traceability matrix includes counterargument and context sources, not only
  positive support.
- A `candidate` row means the source was used in the Stage 1 research trail; it
  should not be read as a final legal or certification-grade citation status.
- Retired rows are preserved only to show source decisions that were made during
  the research process. The display-prompt claim was retired on 2026-11-09.
- The May 2026 self-check passed every citation, including the display-prompt
  claim the sources contradict. The 2026-11-09 rerun and what it says about a
  single model's citation verdicts are in `verification_report.md`.

## Best Next Read

Read `source_to_claim_matrix.md` when you want the exact source-to-claim links.
Read `bibliography.md` when you want the source families without the full matrix.

