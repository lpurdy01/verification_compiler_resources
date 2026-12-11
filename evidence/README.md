# Evidence Bundle

This directory holds the public traceability and self-verification artifacts
behind the whitepaper.

## Quick Path

1. Read `claim_support_summary.md`.
2. Read `bibliography.md`.
3. Read `prototype_notes.md`.
4. Open the dense files only if you want the full trace:
   `source_to_claim_matrix.md`, `requirements.md`, and
   `verification_report.md`.

Current contents:

- `claim_support_summary.md`: quick map of the major claim families.
- `bibliography.md`: guided source-family overview.
- `requirements.md`: Stage 1 Verification Compiler requirements.
- `source_to_claim_matrix.md`: source-to-claim traceability map.
- `verification_report.md`: report from running the prototype on version 1.2 of
  the whitepaper (2026-12-09), set beside the 2026-11-09 run on version 1.1.
- `verification_run_2026-12-09/`: that run's record: every verdict with its model,
  version, response id and package and prompt hashes (`results.jsonl`), the
  packages, the hashes of every input (`manifest.json`), the prototype as run
  (`prototype.patch`), and the five source notes written for version 1.2.
- `verification_run_2026-11-09/`: the run's record: every verdict with its model,
  version, response id and package and prompt hashes (`results.jsonl`), the
  packages themselves (May's and the rerun's), the hashes of every input
  (`manifest.json`), the changes made to the prototype for the run
  (`prototype.patch`), the source notes written for it, and that run's report,
  with what the May 2026 run passed that later checks found wrong
  (`verification_report.md`).
- `prototype_notes.md`: short explanation of what the prototype did and did not
  verify.
- `prototype_plan.md`: design of the self-verification prototype.
- `research_map.md`: guide to the research material behind the package.

The self-verification prototype is evidence about internal consistency,
coverage, and source-note support. It is not independent certification of the
concept and does not verify every primary source directly.
