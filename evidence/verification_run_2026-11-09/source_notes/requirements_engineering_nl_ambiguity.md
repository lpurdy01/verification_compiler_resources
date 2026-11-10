# Requirements Engineering — Natural Language Specification Problems

## Provenance

raw_file: null
raw_url: https://doi.org/10.1145/237432.237434
summary_method: llm-from-url
method_note: Zave & Jackson quoted from the paper (PDF linked below), read 9 Nov 2026; Davis not read
summary_verified: partial (Zave & Jackson read; Davis not)

## Source

**Primary:** Zave, P., & Jackson, M. (1997). "Four Dark Corners of Requirements Engineering." *ACM Transactions on Software Engineering and Methodology (TOSEM)*, 6(1), pp. 1–30. DOI: https://doi.org/10.1145/237432.237434. PDF: https://cse.msu.edu/~chengb/RE-491/Papers/dark-corners-re-zave-jackson.pdf

**Secondary:** Davis, A. M. (1993). *Software Requirements: Objects, Functions, and States.* Prentice-Hall. ISBN 978-0-13-805763-3.

**Tertiary (if needed):** Berry, D. M., & Kamsties, E. (2009). "Ambiguity in Natural Language Requirements Specifications." In *Formal Methods for Requirements Engineering*, Springer. https://link.springer.com/chapter/10.1007/978-3-540-89778-1_1

## Why It Matters

The Verification Compiler exists specifically because natural language requirements are structurally insufficient — they embed implicit assumptions that are never written down, and those assumptions cause implementations to diverge from intent. These sources establish this as a recognized, studied problem in the requirements engineering literature, not just a practical observation. They ground the "English as a Specification Medium" motivation in peer-reviewed research.

## Useful Claims

- Zave & Jackson (1997), p. 2: their four conclusions are "(1) All the terminology used in requirements engineering should be grounded in the reality of the environment for which a machine is to be built. (2) It is not necessary or desirable to describe (however abstractly) the machine to be built ... (3) ... it is essential to identify which actions are controlled by the environment, which actions are controlled by the machine, and which actions of the environment are shared with the machine ... (4) The primary role of domain knowledge in requirements engineering is in supporting refinement of requirements to implementable specifications."
- On ambiguity: "It is well known that pinning down the real-world meaning of a primitive term can be extremely difficult—it can be fraught with subtleties and ambiguities. Everyone with experience in requirements engineering has, in some situation, used a term freely for a long time before noticing that its meaning is unclear."
- So Zave & Jackson support the paper's first two bullets (ambiguity; domain assumptions that must be written down). They do not discuss code evolving faster than requirements documents.
- Davis (1993), a textbook on natural-language and formal requirements, was not read for this note; it is cited for ambiguity and incompleteness of natural-language requirements.

## Requirements Impact

Justifies the Verification Compiler's requirement that all requirement-to-code trace links be explicit graph edges (not implicit or assumed). The graph traversal only works if implicit assumptions are surfaced as explicit nodes; these sources explain why that requirement is non-trivial.

## Follow-Up Questions

- Is there a Zave & Jackson follow-up or a safety-specific requirements engineering paper (e.g., Leveson *Engineering a Safer World*, 2012) that directly addresses this problem in safety-critical contexts? The current citations are general RE; a safety-domain source would strengthen the claim for this audience.
- How does the Verification Compiler handle requirements that cannot be expressed as explicit graph nodes — are those out of scope for Stage 1?
