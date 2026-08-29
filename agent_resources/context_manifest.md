# Context Manifest

Use this as the agent hand-off map. Read only what is needed for the user's
current question.

## Essential

- `agent_resources/agent_brief.md`: compressed thesis and boundaries.
- `CONCEPT_MAP.md`: one-page mental model.
- `agent_resources/implementation_conversation_guide.md`: interview flow for
  applying the idea to a real case.
- `agent_resources/critique_checklist.md`: failure modes and review questions.
- `agent_resources/open_questions.md`: unresolved design questions that should
  stay open during implementation discussion.

## Whitepaper

- `whitepaper/verification_compiler_whitepaper.md`: full argument.
- `whitepaper/verification_compiler_whitepaper.pdf`: human-facing formatted
  version.

## Evidence

- `evidence/requirements.md`: Stage 1 system requirements.
- `evidence/claim_support_summary.md`: fast map of major claim families.
- `evidence/bibliography.md`: guided source-family overview.
- `evidence/source_to_claim_matrix.md`: claim support map.
- `evidence/verification_report.md`: self-verification prototype output.
- `evidence/prototype_notes.md`: what the prototype does and does not show.
- `evidence/prototype_plan.md`: original self-verification prototype structure.
- `evidence/research_map.md`: source families and previous-work orientation.

## Answering Policy

When using this package, be clear about the distinction between:

- developmental LLM review and authority-bearing human review;
- verification and validation;
- evidence completeness and actual safety;
- deterministic query assembly and non-deterministic model output;
- research-stage architecture and a qualified production tool.
