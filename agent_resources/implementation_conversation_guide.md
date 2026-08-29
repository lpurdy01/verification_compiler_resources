# Implementation Conversation Guide

Use this guide to interview a user before proposing a Verification Compiler
implementation. The goal is to find the smallest useful slice and the correct
rigor level.

## First Questions

1. What kind of system are you building?
2. What goes wrong if it fails?
3. Are you aiming for formal certification, internal assurance, or ordinary
   engineering quality?
4. Where do requirements live today?
5. Where do tests and test results live today?
6. What code units are the natural review units: functions, files, modules,
   services, components, or requirements?
7. What evidence already exists but is hard to assemble?
8. Who has authority to accept a review result?

## Choose A Tier

### Tier 1: Development Teams

Use when failure is costly but not safety-certification critical. The agent may
help prototype LLM review in CI as a quality/readiness signal.

Good first output: a dashboard or report that identifies missing requirement
links, stale tests, and uncertain review packages.

### Tier 2: Safety-Focused Teams

Use when human review matters and evidence should survive audit, but no formal
certification package is being submitted yet.

Good first output: VQPs rendered for human review, with LLM pre-screening hidden
until after the human sees the evidence.

### Tier 3: Certification Programs

Use only with qualified domain experts. The LLM may support development-cycle
feedback, but final authority remains human and process-driven.

Good first output: deterministic graph construction, reproducible VQP assembly,
immutable evidence records, and a plan for tool qualification of deterministic
components.

## Minimal Prototype Scope

Recommend a prototype only after the user names:

- one repository or subsystem;
- one requirement source;
- one test evidence source;
- one code-unit granularity;
- one review question type;
- one owner for human acceptance.

If they cannot name these, start with requirements and traceability hygiene
instead of LLM review.

## Design Dimensions To Explore

Instead of prescribing a schema up front, compare possible designs along these
dimensions:

- artifact boundaries: function, module, service, requirement, subsystem;
- traceability strategy: explicit links, generated candidate links, imported ALM
  links, or hybrid;
- source addressing: line ranges, section IDs, document anchors, content hashes;
- review package assembly: graph traversal, retrieval, build-system integration,
  or requirements-database export;
- evidence lifecycle: append-only records, versioned snapshots, signed reports,
  or CI artifacts;
- reviewer workflow: LLM pre-screen, human-only review, challenge model,
  sampling, or escalation queue;
- metric design: missing evidence counts, stale evidence counts, readiness
  bands, per-requirement status, or no aggregate metric.

The best answer may differ by domain. A web reliability team, an embedded
firmware team, and a formal certification program should not all receive the
same design.

## When To Push Back

Push back if the user wants:

- a single global "is my system safe?" score;
- certification claims from LLM output;
- model review without stable requirements;
- evidence summaries with no source text or source IDs;
- broad codebase review before defining bounded review units;
- automatic acceptance of model pass verdicts in high-consequence contexts.
