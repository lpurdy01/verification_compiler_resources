# Publishing Notes

## Preferred GitHub Entry

GitHub should land readers on `README.md`, which immediately points to:

1. the whitepaper PDF;
2. `FOR_AGENTS.md`;
3. `BOUNDARIES.md`;
4. `CONCEPT_MAP.md`.

That order is deliberate. The preferred human path is the PDF first. The agent
path exists to support discussion after the human-facing thesis is available.

## Before Publishing

- Choose a repository name.
- Confirm the CC BY 4.0 license choice for prose, figures, and documentation.
- Update `CITATION.cff` if the release title, version, or date changes.
- Decide whether the prototype code itself belongs here; current package bias is
  no, because the goal is discussion and experimentation rather than copying one
  implementation.
- Run a fresh-agent test using only this folder.
- Re-open the PDF from the package path and skim all figure/code-heavy pages.
- Confirm no private audio, credentials, raw copyrighted source text, or scratch
  render outputs are present.

## Suggested Repo Description

Companion resources for "The Compiler For Trust": a whitepaper, evidence trail,
and agent discussion pack for exploring verification compilers.

## Suggested Topics

- verification
- software-assurance
- requirements-engineering
- ai-agents
- llm-evaluation
- safety-critical-software
- traceability
