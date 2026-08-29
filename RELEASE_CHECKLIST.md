# Release Checklist

## Whitepaper

- [x] Finalize public title and subtitle.
- [x] Rename/copy final Markdown into `whitepaper/verification_compiler_whitepaper.md`.
- [x] Remove draft-only release labels and not-for-distribution notices.
- [ ] Confirm all figures render and captions match figure order.
- [x] Rebuild PDF and HTML with `python3 whitepaper/build_pdf.py --layout report`.
- [x] Copy final PDF/HTML into this package.
- [ ] Run a final link/citation pass on every reference URL and citation label.

## Evidence

- [x] Copy `project_wiki/requirements/verification_compiler_requirements.md` to
  `evidence/requirements.md`.
- [x] Copy `project_wiki/traceability/source_to_claim_matrix.md` to
  `evidence/source_to_claim_matrix.md`.
- [x] Copy `verification_prototype/data/verification_report.md` to
  `evidence/verification_report.md`.
- [x] Decide whether to publish `verification_prototype/data/graph.json` and
  `verification_prototype/data/vqps.json`.
- [x] Curate source notes into `evidence/source_notes/` or a bibliography file.
- [x] Label self-verification limits clearly: the prototype verifies source-note
  summaries and whitepaper coverage, not the primary source corpus itself.

## Agent Resources

- [x] Finalize `agent_resources/agent_brief.md`.
- [x] Finalize `agent_resources/implementation_conversation_guide.md`.
- [x] Finalize `agent_resources/critique_checklist.md`.
- [x] Finalize `agent_resources/open_questions.md`.
- [x] Confirm agent resources do not over-prescribe a schema or implementation.
- [ ] Test the bundle with a fresh agent session and capture missing context.

## Publication Hygiene

- [x] Add `LICENSE`.
- [x] Add `CITATION.cff` or a simple citation block in README.
- [x] Add a clear non-certification disclaimer.
- [x] Add standalone `.gitignore`.
- [x] Add publishing notes with preferred GitHub entrypoint.
- [ ] Add repository topic tags and a short description.
- [x] Confirm `.gitignore` excludes generated media, credentials, caches, and
  local review outputs.
- [x] Confirm no raw human audio, private notes, or credential material is in the
  package.
