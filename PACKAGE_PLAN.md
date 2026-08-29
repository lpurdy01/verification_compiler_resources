# Companion Asset Package Plan

## Goal

Publish a small Git repository linked from the video description that lets
people do three things:

1. Read the final whitepaper.
2. Inspect the requirements, claim support, and self-verification evidence.
3. Hand a compact context bundle to an agent so it can help them explore,
   critique, or prototype their own Verification Compiler.

The package should feel like a research artifact plus an implementation
conversation kit, not a polished product SDK. It should deliberately avoid
over-specifying schemas or implementation details that other agents and builders
should experiment with.

## Current Source Inventory

Use these workspace sources as the upstream material:

| Package Area | Workspace Source | Status |
|---|---|---|
| Whitepaper Markdown | `whitepaper/verification_compiler_whitepaper.md` | Public v1.0 source created from the final composition |
| Whitepaper PDF/HTML | `whitepaper/out/verification_compiler_whitepaper.pdf`, `whitepaper/out/verification_compiler_whitepaper.html` | Public v1.0 export generated |
| Figures | `whitepaper/diagram*_rendered.png`, `whitepaper/diagram6_deployment_tiers.png`, `whitepaper/diagram7_development_path.png` | Include final rendered figures only |
| Requirements | `project_wiki/requirements/verification_compiler_requirements.md` | Include as technical backbone |
| Claim Traceability | `project_wiki/traceability/source_to_claim_matrix.md` | Include after final citation scrub |
| Source Notes | `project_wiki/sources/*.md` | Include curated subset, not raw copyrighted sources |
| Prototype Plan | `verification_prototype/PLAN.md` | Include as example architecture/prototype rationale |
| Prototype Report | `verification_prototype/data/verification_report.md` | Include as self-verification evidence |
| Prototype Graph/Data | `verification_prototype/data/graph.json`, `verification_prototype/data/vqps.json`, selected `data/results/*.json` | Do not include by default; too easy to mistake for a recommended schema |

## Do Not Publish

- Raw human audio or timing-rich human narration artifacts.
- API keys, credential files, local `.env` files, or generated model logs that
  might contain credentials.
- Licensed or third-party copyrighted source text that cannot be redistributed.
- Generated video render trees, Manim media folders, or scratch review outputs.
- The separate `representation_transform_visuals/` project.

## Release-Critical Work

1. **Freeze the whitepaper source.**
   Public v1.0 source now lives at
   `whitepaper/verification_compiler_whitepaper.md`.

2. **Run one final editorial pass.**
   Check title, abstract, section order, figure captions, terminology, typo
   consistency, and claims that sound stronger than Stage 1 supports.

3. **Regenerate final artifacts.**
   Public v1.0 PDF/HTML exports exist under `whitepaper/out/` and have been
   copied into this package.

4. **Curate evidence.**
   Requirements, source-to-claim matrix, claim-support summary, bibliography,
   prototype notes, prototype plan, and self-verification report are now included.
   Dense artifacts are labeled as Stage 1 research artifacts rather than final
   product specifications.

5. **Build the agent context layer.**
   A compressed briefing, conversation guide, critique checklist, open questions,
   and context manifest are included. Implementation details remain open so
   agents can propose and compare their own designs.

6. **Add publication hygiene.**
   Add license, citation metadata, repo description, release tag, and a short
   "what this is / is not" disclaimer.

7. **Smoke-test with a fresh agent.**
   Start a new assistant session with only this folder and ask it to explain,
   critique, and adapt the Verification Compiler to a sample project. Fix any
   missing context.

## Suggested Milestones

### M1: Package Spine

- README explains audience, status, and navigation.
- Agent resources exist.
- Release checklist exists.
- No large or private artifacts copied.

### M2: Whitepaper Freeze

- Final Markdown copied into `whitepaper/`.
- Final PDF and HTML copied into `whitepaper/`.
- Figures copied into `whitepaper/figures/`.
- Internal draft labels removed or replaced with release metadata.

### M3: Evidence Bundle

- Requirements and traceability matrix copied into `evidence/`.
- Prototype verification report copied into `evidence/`.
- Bibliography and source-family summary added instead of raw source-note dump.
- README explains limitations of the self-verification prototype.

### M4: Agent Hand-Off Test

- A fresh agent can answer "what is the Verification Compiler?"
- A fresh agent can interview a user about their codebase and rigor needs.
- A fresh agent can point out when the idea is overkill or unsafe to apply.
- A fresh agent can sketch multiple Stage 2 prototype directions without
  treating this package as a fixed schema.

## Open Decisions

- Repository name: `verification-compiler`, `verification-compiler-resources`,
  or `compiler-for-trust`.
- License: likely Apache-2.0 or MIT for any future example code, plus CC-BY-4.0
  for prose/figures if you want reuse with attribution.
- Whether to include runnable prototype code or only its report and conceptual
  context.
- Whether to include all source notes or only a short curated bibliography.
