# Research Map

This package is built from a larger research workspace. The files included here
are curated to support discussion without publishing the whole workspace.

## Primary Public Artifact

- `../whitepaper/verification_compiler_whitepaper.md`
- `../whitepaper/verification_compiler_whitepaper.pdf`

The whitepaper is the readable thesis: problem, architecture, limitations, and
Stage 2 direction.

## Evidence Backbone

- `requirements.md`: the Stage 1 requirements baseline used to check whether
  the whitepaper describes its own proposed system clearly.
- `source_to_claim_matrix.md`: the claim-support map used by the prototype.
- `verification_report.md`: the latest structured self-verification report.
- `prototype_plan.md`: how the self-verification prototype was structured.
- `prototype_notes.md`: interpretation and limits of the prototype.

## Source Families Behind The Argument

The larger workspace contains source notes for:

- safety-critical software verification and traceability;
- DO-178C / DO-330 public guidance and secondary sources;
- NASA software assurance requirements;
- ISO 26262 and IEC 62443 public references;
- requirements-engineering ambiguity;
- model/task-specific accuracy;
- LLM requirement-conformance overcorrection;
- decomposition and assume-guarantee reasoning;
- automation bias and human review safeguards;
- regulatory AI activity in aviation and automotive.

Raw PDFs and copyrighted source texts are not included in the companion package.
The public release should point readers to source URLs and include only summary
notes or traceability tables that are safe to redistribute.

## How An Agent Should Use This

Use the research map to orient discussion, not to close it. The useful question
is not "how do I copy this exact design?" but:

- Which part of my project creates verification debt?
- Which artifacts already exist?
- What would count as evidence here?
- What should be reviewed by a model, a human, a deterministic tool, or not at
  all?
- What would make the process auditable enough for my actual risk level?

