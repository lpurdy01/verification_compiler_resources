# Agent Brief: Verification Compiler

## One-Sentence Thesis

A Verification Compiler turns a project into a traceable artifact graph, traverses
that graph deterministically, assembles bounded verification query packages, and
stores human or model review results as auditable evidence records.

## Core Problem

AI made generating software artifacts cheaper: code, tests, docs, design notes,
review summaries, and migration plans. It did not make trusting those artifacts
cheap. The bottleneck moves from generation to verification: which requirement
was checked, against which code version, with which evidence, by whom, and can
the result be reproduced later?

## Core Architecture

- **Artifact graph**: requirements, code units, tests, results, static analysis,
  source regions, and review records are nodes connected by typed edges.
- **Deterministic traversal**: graph state determines the review packages; the
  same graph produces the same VQPs.
- **VQP**: a Verification Query Package containing the bounded evidence needed to
  review one obligation.
- **Dual-mode review**: the same VQP can be reviewed by an LLM during development
  or by a human for authority-bearing review.
- **Evidence record**: verdict, rationale, citations, reviewer identity, prompt
  or model version, timestamp, and code version are stored immutably.
- **VRM**: the Verification Readiness Metric summarizes evidence completeness and
  staleness. It is a development signal, not a safety score.

## Strong Boundaries

- Do not say the LLM certifies safety-critical software.
- Do not treat a chat answer as evidence.
- Do not conflate model suitability with verification readiness.
- Do not hide disagreement between model and human reviewers.
- Do not truncate evidence to make a query fit; split or refactor the VQP.
- Do not include stale source or code evidence without marking it stale.

## Productive Exploration Frame

When helping someone explore the idea, keep the first discussion narrow:

1. A small requirements set.
2. A small code scope, ideally functions or modules with clear boundaries.
3. Explicit requirement-to-code links.
4. Existing tests and test results.
5. A deterministic VQP assembler.
6. Structured review records.
7. A simple report showing missing, stale, passed, failed, and uncertain areas.

These are not prescribed schema choices. They are pressure points to discuss:
where is the evidence, what is the unit of review, what changes over time, who
has authority, and what would make a result auditable instead of merely
plausible?
