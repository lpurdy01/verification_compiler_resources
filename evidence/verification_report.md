# Whitepaper Verification Report

Public package note: this report is evidence of a Stage 1 self-check. It is not
external certification, and it does not prove the concept works on a real
codebase. Its value is narrower: it shows that the whitepaper was checked
against its requirements and source-claim map using structured review packages.

Generated: 2026-12-09
Verification agent: `models/gemini-4-argon` (provider reports version `gemini-4-argon`)

---

## Verification Readiness Metric (VRM)

**VRM = 0.979** (0.0–1.0)

| Component | Score | Detail |
|---|---|---|
| Citation accuracy | 0.97 | 38/39 citations pass |
| Requirement coverage | 0.98 | 30 covered, 1 partial, 0 missing / 31 total |
| Orphan findings | — | 0 structural anomalies |

This is the prototype's VRM for a document: 0.5 × citation pass rate + 0.5 × requirement coverage (a partial counts 0.5). It is not the whitepaper's VRM formula (the mean of C_v(i) over requirements), which measures evidence completeness on a codebase.

---

## How This Run Was Done (9 Dec 2026)

- **What was checked:** version 1.2 of the whitepaper (without its version and status lines and its Self-Verification
  Record section, which describe the runs), against `requirements.md` and `source_to_claim_matrix.md`. Version 1.2
  changes the section on LLMs as a new category (whether DO-330 applies to a model depends on how its output is used,
  citing Liu et al., 2025), writes "no verification-independence requirement" for DAL C/D in two places, and adds to
  Related Work three results in which models write machine-checked proofs (Lucas et al., Kohli and Chaudhuri, Lavaee
  and Philipose, all 2026) and DO-333's objective "Requirements formalization is correct" (Cofer and Miller, 2014).
- **Packages:** built by the same prototype as the 9 November run, with one change: the five new sources are mapped
  to their citation markers. One bounded package per claim-source pair (39: the 34 of November and one for each new
  source) and per requirement (31). Of the 65 packages also asked in November, 40 are byte for byte the same and 25
  differ, because a section they quote changed. All are in `verification_run_2026-12-09/packages_2026-12-09.json`,
  each with its SHA-256.
- **Evidence in the packages:** the five new source notes quote the primary source (the NASA report and the Liu et
  al. paper read as PDFs; the three result pages read on the web), with the date read
  (`verification_run_2026-12-09/source_notes/`). The other notes are unchanged from November.
- **Models:** the same as November, so the numbers compare. `models/gemini-4-argon` (Google Gemini API; the provider
  still reports version 3.0) gives the verdicts the score counts. `openai/gpt-6.1-sol` (OpenRouter) answered the same
  39 citation packages with the same prompt; it does not enter the score. Same prompts and formula as May and November.
- **Not repeated:** November's control run (May's packages re-asked). Nothing in it depends on the paper's text.
- **Record:** every verdict, with model, provider-reported version, response id, token use, time and the two hashes,
  is in `verification_run_2026-12-09/results.jsonl`; input, code and prompt hashes in `manifest.json`; the prototype
  as run, against its public baseline, in `prototype.patch`. The November report is kept as
  `verification_run_2026-11-09/verification_report.md`.
  After the run, the five new notes' provenance field `summary_method` was renamed to the prototype validator's
  vocabulary (`validate.py` then passes); that block is not in the packages, which rebuild byte for byte the same.
- **By hand:** every package either model did not pass, and every requirement not `covered`, was checked against the
  source or the paper's text (below). Reference details are outside what this prototype checks; a citation checker
  with no model in it checked the references' identifiers on 9 Dec 2026: 1 of 34 flagged, arXiv 2603.00539, on the
  same two sentences as before, which describe the whitepaper's own design rather than the paper.

## November and Now, Side by Side

| | 9 Nov 2026 | 9 Dec 2026 |
|---|---|---|
| Paper | version 1.1 | version 1.2 |
| Model giving the verdicts | Gemini 4 Argon | Gemini 4 Argon |
| Citation packages | 34: 33 pass, 1 uncertain | 39: 38 pass, 1 uncertain |
| Requirement packages | 31: 30 covered, 1 partial (REQ-1-4) | 31: 30 covered, 1 partial (REQ-1-4) |
| **Prototype VRM** | **0.977** | **0.979** |
| Second model, citations | GPT-6.1 Sol: 24 of 34 pass, 10 uncertain | GPT-6.1 Sol: 30 of 39 pass, 9 uncertain; with the first model's coverage, 0.877 |

The score moved only because five passing packages were added. The uncertain verdict is the same claim as in
November, on the same package (identical hash): the Zave and Jackson citation supports the first two of the six
problems listed under it, as the source note says. That sentence of the whitepaper is unchanged; the citation could
move to the two bullets it supports. REQ-1-4 is partial for the same reason as in November: its package cuts the
section off mid-list, before the three invariants the paper states.

All five new citation packages passed on the first model (confidence 0.98 to 1.00), as they did on the second (0.94 to 0.99), but none of them held the sentence of the
paper that cites its source. The prompt cuts each section to its first 1,500 characters: the subsection where Liu et
al. is cited starts after that point in its section, and the Related Work paragraph on proofs comes after the
assume-guarantee paragraph, past the cut. So those five passes say that the matrix's wording of each claim agrees with
the note, not that the paper's sentences do. The paper's sentences were checked by hand against the sources on 9 Dec
2026 (below).

## Verdicts Checked by Hand

Every citation package that either model did not pass. All nine were also not passed in November, with the same
reasons; seven of the nine packages are identical to November's, and the other two differ only in the paper text
they quote. November's checks stand, and are repeated here in short (the full entries are in
`verification_run_2026-11-09/verification_report.md`).

| Claim | Source | Model said | Checked |
|---|---|---|---|
| `CLAIM-natural-language-specifications-are-ambiguous-imp` | `SRC-requirements-engineering-nl-ambiguity` | both: uncertain; supports two of the six problems | Right (Zave and Jackson read; Davis not). Open in the paper: the citation could move to the two bullets it supports |
| `CLAIM-display-prompts-to-verify-automated-directives-did` | `SRC-mosier-1998-teams-hfes` | second: "bias persisted" is weaker than "did not reduce" | Fair for this source alone; the paper cites it beside Skitka (1998), whose text says it directly. Holds |
| `CLAIM-no-regulator-has-adopted-guidance-specific-to-llm` | `SRC-easa-npa-2025-07` | second: the NPA cannot show that no regulator has adopted guidance | Right: that half rests on a search on 5 Nov 2026, not on the NPA. The EASA half holds |
| `CLAIM-formal-verification-can-be-applied-as-a-post-proce` | `SRC-llm-veriguard` | second: VeriGuard verifies a policy and monitors actions | Right about the matrix row; the paper lists VeriGuard but cites it in no sentence |
| `CLAIM-do-330-tool-qualification-requires-structured-obje` | `SRC-faa-ac-20-115d` | second: "should produce equivalent records" is a proposal | Right about the matrix row's wording; the paper's DO-330 sentences hold |
| `CLAIM-human-reviewer-qualification-in-do-178c-is-informa` | `SRC-rierson-do178c` | second: a summary, not the cited passage | Read in Rierson in November. Holds |
| `CLAIM-do-178c-independence-a-tool-s-may-be-used-to-ac` | `SRC-rierson-do178c` | second: the quotation is cut off | Package limit (notes cut at 2,000 characters). Holds |
| `CLAIM-decomposing-verification-into-bounded-task-specif` | `SRC-agent-decomposition-literature` | second: results not in the package | Package limit; Reinpold's figures are in their own package, which both models passed |
| `CLAIM-traceability-link-requirements` | `SRC-nasa-std-8739-8b` | second: "bidirectional" and the other standards are not in the note | Package limit and a broad matrix row; the paper cites DO-178C sources for bidirectional traceability |

The second model passed `CLAIM-dccc-tools-such-as-vectorcast-coupling-ldra-and-r`, which it had marked uncertain in
November on the identical package: the same model and package do not always give the same verdict.

**The sentences version 1.2 added or changed**, which no package held, checked against the sources on 9 Dec 2026:

| Sentence | Source | Checked |
|---|---|---|
| Whether DO-330 applies depends on how a model's output is used; a tool whose output is verified needs no qualification; TQL-5 as a black box if run deterministically [Liu et al., 2025] | Liu et al., PDF; DOI record | Holds: the two 12.2 conditions, "may be treated as a 'black box'", "require the ML model to be completely deterministic". No LLM is qualified in the paper, and the whitepaper says it does not rely on it |
| Anthropic and Theorem: 239 entry points, 123 libraries, RISC-V, bugs patched, no crash up to 64 MB, single-threaded static binary, specifications derived mechanically from the fuzz tests [Lucas et al., 2026] | Anthropic's page | Holds, each figure and condition as the page states it |
| DeepMind: Lean-checked proofs that the compiled code of the Signal protocol meets key security properties; specifications reviewed by human experts one by one [Kohli & Chaudhuri, 2026] | DeepMind's blog | Holds ("with human experts reviewing every one"; "the compiled code fulfills the key security properties") |
| PDD Kit: the agent writes Rust code and its Verus proof; the team reviews the intent, not the code [Lavaee & Philipose, 2026] | Microsoft Research's blog | Holds ("the coding agent writes the proof and Verus checks every step"; "never read the generated code line-by-line") |
| DO-333 "Requirements formalization is correct", FM.A-3.10, 4.16, 5.12; met by review at the two requirement levels [Cofer & Miller, 2014] | NASA/CR-2014-218244, PDF | Holds, quoted as written; at source code level (FM.A-5.12) the case study met it by tool qualification, which the sentence does not claim otherwise |
| "No verification-independence requirement" at DAL C/D | Rierson, section 9.3 | Holds: Rierson counts verification objectives needing independence (none at C and D); some quality assurance objectives at C and D still need it, which is why the word was narrowed |

## After the Run: Corrections from the Quality Pass (11 Dec 2026)

A reviewer who did not write version 1.2 read the five new sources again and the changed pages of the PDF. These
changes were made after this run, which did not see them:

- **Section 4.1.** Liu et al. make determinism one of several conditions (with the scope of use, the environment,
  input constraints, a confidence threshold and timing), so the sentence now reads "if, among other conditions, it is
  run deterministically". "It has no fixed algorithm to describe" became "its behavior comes from learned weights
  rather than an algorithm that can be described": a model's forward pass is a fixed algorithm; what cannot be
  described is what its weights learned. Four paragraphs were reworded without em dashes, no claim changed.
- **Sections 6 and 8.** "LLMs can operate freely as development tools" and "LLM review can operate freely" at DAL C/D
  said more than the absence of a verification-independence requirement allows: the developer of an item may verify
  it, but the output of a model is still verified by a person (a tool whose output is not verified needs
  qualification at any level, as section 4.1 says). Both sentences now say so.
  On the second reader's notes, section 8 also says the architecture "is designed to support" the independence
  requirements (was "directly supports", a Stage 1 proposal), and that at DAL A/B the final pass meets independence
  when done "by engineers independent of the developer".
- **Section 12.** DeepMind's page also says the agents "highlighted areas that needed a second look by a human –
  just one percent of the codebase", so people did not review the specifications alone. The sentence adds it, and
  "in two of them people review mainly the specification". The DeepMind source note's "people review the
  specifications, not the proofs or the code" is wrong for the same reason; the note stays as this run used it, and
  this line corrects it.

The other sentences in the table above were confirmed against the sources a second time, the NASA report's FM.A-5.12
(source code, met by tool qualification, p. 165) included.

## Limits of This Run

- The new source notes were written by a Claude model, the same family that wrote the version 1.2 changes; their
  quotes are checked against the sources by a reviewer who did not write them before the paper goes out.
- Packages cut source notes at 2,000 characters and each paper section at 1,500 (3,000 in all), so the sentence that
  cites a source is often not in its package. None of the five new packages holds the sentence it is about (above).
- The score counts passes and ignores confidence and disagreement, so a second model's doubt cannot lower it.
- Sentences that cite nothing are not packaged: the "no verification-independence requirement" wording rests on
  Rierson's count of verification objectives (section 9.3) and was checked against that, not by this run.
  Requirement coverage was judged by one model only.
- The paper's Self-Verification Record section, version line and prototype status were written after the run, and the
  run did not check them.

---

## Second Model on the Same Citation Packages

Second model: `openai/gpt-6.1-sol` (provider reports version `openai/gpt-6.1-sol`). It answered the same 39 Type A packages with the same prompt (package hashes identical).

Citation accuracy by the same formula: 0.77 (30/39 pass). The models gave different verdicts on 8 of 39 packages.

| Claim | Source | First model | Second model |
|---|---|---|---|
| CLAIM-decomposing-verification-into-bounded-task-specif | SRC-agent-decomposition-literature | pass (0.95) | uncertain (0.86) |
| CLAIM-display-prompts-to-verify-automated-directives-did | SRC-mosier-1998-teams-hfes | pass (0.95) | uncertain (0.93) |
| CLAIM-do-178c-independence-a-tool-s-may-be-used-to-ac | SRC-rierson-do178c | pass (0.95) | uncertain (0.96) |
| CLAIM-do-330-tool-qualification-requires-structured-obje | SRC-faa-ac-20-115d | pass (0.95) | uncertain (0.95) |
| CLAIM-formal-verification-can-be-applied-as-a-post-proce | SRC-llm-veriguard | pass (0.95) | uncertain (0.92) |
| CLAIM-human-reviewer-qualification-in-do-178c-is-informa | SRC-rierson-do178c | pass (0.95) | uncertain (0.94) |
| CLAIM-no-regulator-has-adopted-guidance-specific-to-llm | SRC-easa-npa-2025-07 | pass (0.95) | uncertain (0.95) |
| CLAIM-traceability-link-requirements | SRC-nasa-std-8739-8b | pass (0.95) | uncertain (0.90) |

---

## Type A — Citation Verification Results

Total citations evaluated: 39

| VQP ID (short) | Claim | Source | Verdict | Conf | Misrep? | Package sha256 |
|---|---|---|---|---|---|---|
| natural-language-specifications-are-ambiguous-imp- | CLAIM-natural-language-specifi | SRC-requirements-eng | **uncertain** | 0.90 | YES | `e93d20feeb8f` |
| across-standards-families-evidence-objectives-and- | CLAIM-across-standards-familie | SRC-iec-62443-public | **pass** | 0.95 | no | `e252b8cf25b6` |
| across-standards-families-evidence-objectives-and- | CLAIM-across-standards-familie | SRC-iso-26262-public | **pass** | 0.95 | no | `02038093c938` |
| aerospace-quality-management-standardizes-coordina | CLAIM-aerospace-quality-manage | SRC-as9100-public-re | **pass** | 0.95 | no | `31e831433885` |
| at-software-level-a-do-178c-objective-a-7-9-6-4-ld | CLAIM-at-software-level-a-do-1 | SRC-ldra-object-code | **pass** | 1.00 | no | `fc79378160af` |
| certification-standards-require-demonstrable-evide | CLAIM-certification-standards- | SRC-beningo-embedded | **pass** | 0.90 | no | `5aa5e94d5882` |
| claude-wrote-rocq-proofs-that-239-fuzz-test-entry- | CLAIM-claude-wrote-rocq-proofs | SRC-lucas-anthropic- | **pass** | 1.00 | no | `c1d6db184f45` |
| dccc-tools-such-as-vectorcast-coupling-ldra-and-r- | CLAIM-dccc-tools-such-as-vecto | SRC-dccc-tool-vendor | **pass** | 0.95 | no | `d58af456f306` |
| decomposing-verification-into-bounded-task-specif- | CLAIM-decomposing-verification | SRC-agent-decomposit | **pass** | 0.95 | no | `caa86c32105f` |
| decomposing-verification-into-bounded-task-specif- | CLAIM-decomposing-verification | SRC-reinpold-require | **pass** | 0.95 | no | `0a3d806ebdd5` |
| display-prompts-to-verify-automated-directives-did | CLAIM-display-prompts-to-verif | SRC-mosier-1998-team | **pass** | 0.95 | no | `faea2719e987` |
| display-prompts-to-verify-automated-directives-did | CLAIM-display-prompts-to-verif | SRC-skitka-1998-deci | **pass** | 1.00 | no | `65c03f9a45b6` |
| do-178c-independence-a-tool-s-may-be-used-to-ac-ri | CLAIM-do-178c-independence-a-t | SRC-rierson-do178c | **pass** | 0.95 | no | `62686025333a` |
| do-330-tool-qualification-requires-structured-obje | CLAIM-do-330-tool-qualificatio | SRC-faa-ac-20-115d | **pass** | 0.95 | no | `5e0cdda46abd` |
| do-333-has-an-objective-requirements-formalizatio- | CLAIM-do-333-has-an-objective- | SRC-cofer-miller-do3 | **pass** | 1.00 | no | `a6a84b5a6ebc` |
| ed-324-arp6983-is-being-drafted-with-publication-e | CLAIM-ed-324-arp6983-is-being- | SRC-eurocae-wg114-ed | **pass** | 1.00 | no | `f645eb40b65a` |
| evidence-and-auditability-requirements-npr-7150-2d | CLAIM-evidence-and-auditabilit | SRC-npr-7150-2d | **pass** | 0.95 | no | `906a2a752bb2` |
| formal-verification-can-be-applied-as-a-post-proce | CLAIM-formal-verification-can- | SRC-llm-veriguard | **pass** | 0.95 | no | `7898d7e07216` |
| human-reviewer-qualification-in-do-178c-is-informa | CLAIM-human-reviewer-qualifica | SRC-rierson-do178c | **pass** | 0.95 | no | `34bb69fa3963` |
| llms-systematically-overcorrect-in-requirement-con | CLAIM-llms-systematically-over | SRC-llm-overcorrecti | **pass** | 0.98 | no | `c1f1931f2d81` |
| model-accuracy-is-task-specific-not-global-accur-l | CLAIM-model-accuracy-is-task-s | SRC-llm-task-specifi | **pass** | 1.00 | no | `32f48eb58209` |
| model-adaptability-is-strong-within-context-but-do | CLAIM-model-adaptability-is-st | SRC-amodei-adaptabil | **pass** | 0.95 | no | `3a002db68161` |
| model-agents-wrote-lean-checked-proofs-that-the-co | CLAIM-model-agents-wrote-lean- | SRC-kohli-alphaproof | **pass** | 1.00 | no | `5a4134a13d37` |
| model-units-need-task-specific-qualification-nasa- | CLAIM-model-units-need-task-sp | SRC-nasa-jacklin-do1 | **pass** | 0.95 | no | `944c90959b2b` |
| model-units-need-task-specific-qualification-riers | CLAIM-model-units-need-task-sp | SRC-rierson-do178c | **pass** | 0.95 | no | `7e57b9011447` |
| no-regulator-has-adopted-guidance-specific-to-llm- | CLAIM-no-regulator-has-adopted | SRC-easa-npa-2025-07 | **pass** | 0.95 | no | `b41b41b8ba84` |
| participants-who-saw-themselves-as-accountable-mad | CLAIM-participants-who-saw-the | SRC-mosier-automatio | **pass** | 0.95 | no | `b55b657fe6eb` |
| pdd-kit-has-a-coding-agent-write-rust-code-and-its | CLAIM-pdd-kit-has-a-coding-age | SRC-lavaee-pdd-kit | **pass** | 0.98 | no | `9b3fd289ec58` |
| regulatory-bodies-actively-engaging-with-ai-in-saf | CLAIM-regulatory-bodies-active | SRC-regulatory-ai-av | **pass** | 0.95 | no | `565aa6f6647c` |
| regulatory-bodies-are-actively-engaging-with-ai-in | CLAIM-regulatory-bodies-are-ac | SRC-regulatory-ai-av | **pass** | 1.00 | no | `dd97d94c9907` |
| safety-critical-verification-depends-on-traceabili | CLAIM-safety-critical-verifica | SRC-nasa-jacklin-do1 | **pass** | 0.95 | no | `fd0d6aa72840` |
| safety-critical-verification-depends-on-traceabili | CLAIM-safety-critical-verifica | SRC-nasa-std-8739-8b | **pass** | 0.95 | no | `1d521e1157d8` |
| safety-critical-verification-depends-on-traceabili | CLAIM-safety-critical-verifica | SRC-rierson-do178c | **pass** | 0.95 | no | `9492ea577c27` |
| the-same-model-scores-45-69-percentage-points-lowe | CLAIM-the-same-model-scores-45 | SRC-anthropic-model- | **pass** | 1.00 | no | `5379a2598656` |
| traceability-link-requirements-nasa-std-8739-8b | CLAIM-traceability-link-requir | SRC-nasa-std-8739-8b | **pass** | 0.95 | no | `de9bc64ad3b8` |
| verification-of-large-systems-decomposes-into-boun | CLAIM-verification-of-large-sy | SRC-cobleigh-assume- | **pass** | 0.95 | no | `dcacd0046a7f` |
| verification-requires-objective-satisfaction-and-l | CLAIM-verification-requires-ob | SRC-faa-ac-20-115d | **pass** | 0.90 | no | `adccb2149fdd` |
| verification-requires-review-analysis-and-test-rie | CLAIM-verification-requires-re | SRC-rierson-do178c | **pass** | 0.95 | no | `52cf0d1c1d7f` |
| whether-do-330-tool-qualification-applies-depends- | CLAIM-whether-do-330-tool-qual | SRC-liu-ml-tool-qual | **pass** | 1.00 | no | `367a92dfc44f` |

### Citation Details (issues only)

#### CLAIM-natural-language-specifications-are-ambiguous-imp
- **Verdict**: uncertain (confidence 0.90)
- **Source**: SRC-requirements-engineering-nl-ambiguity
- **What source says**: Zave & Jackson (1997) argue that pinning down the real-world meaning of primitive terms in requirements is fraught with ambiguity, and that domain knowledge and assumptions must be explicitly articulated to refine requirements into specifications. They do not discuss code evolution, specification drift, test completeness, or traceability degradation.
- **Rationale**: The cited source (Zave & Jackson, 1997) directly supports the claims regarding ambiguity and implicit domain assumptions in requirements engineering. However, as the source notes themselves explicitly admit, Zave & Jackson do not discuss implementation drift (code evolving faster than requirements documents) or the remaining three bullet points listed under the citation in the whitepaper. Furthermore, the secondary citation (Davis, 1993) was not verified in the source note.
- **Misrepresentation**: The whitepaper cites Zave & Jackson (1997) and Davis (1993) ahead of a six-bullet list of problems, including 'implementation may drift from intent — code evolves faster than requirements documents,' 'verification evidence may be incomplete,' and 'compliance artifacts may become disconnected,' which the source note explicitly states are not covered by Zave & Jackson.
- **Scope caveat**: Davis (1993) is also cited for this list, and the source note admits Davis (1993) was not read for verification.

---

## Type B — Requirement Coverage Results

Total requirements evaluated: 31

| Requirement | Verdict | Conf | Best Section |
|---|---|---|---|
| REQ-1-1 Node Types | **covered** | 0.98 | Concept: Verification Compiler / The Art |
| REQ-1-2 Edge Types | **covered** | 1.00 | Concept: Verification Compiler / The Art |
| REQ-1-3 DAG Structure Invariant | **covered** | 1.00 | Concept: Verification Compiler / The Art |
| REQ-2-1 Context-Window Bounded Queries | **covered** | 1.00 | Concept: Verification Compiler / Graph T |
| REQ-2-2 Traversal Completeness | **covered** | 1.00 | Concept: Verification Compiler / Graph T |
| REQ-2-3 Version Consistency | **covered** | 1.00 | Concept: Verification Compiler / Graph T |
| REQ-3-1 Structured Query Format | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-3-2 Structured Result Format | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-3-3 Dual-Mode Interoperability | **covered** | 1.00 | Concept: Verification Compiler / Dual-Mo |
| REQ-3-3b LLM Result Status and Determinism | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-3-4 Conflict Resolution | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-3-5 Prompt Configuration Control | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-4-1 Per-Query Confidence | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-4-2 Verification Readiness Metric (VRM) Form | **covered** | 0.95 | Concept: Verification Compiler / Verific |
| REQ-4-3 Model Accuracy Profile and Model Suitabi | **covered** | 1.00 | Concept: Verification Compiler / Verific |
| REQ-5-1 Immutable Evidence Records | **covered** | 1.00 | Concept: Verification Compiler / Evidenc |
| REQ-5-2 Full Provenance | **covered** | 1.00 | Concept: Verification Compiler / Evidenc |
| REQ-5-3 Exportable Evidence Package | **covered** | 1.00 | Concept: Verification Compiler / Evidenc |
| REQ-6-1 Automation Bias Mitigation | **covered** | 1.00 | Concept: Verification Compiler / Automat |
| REQ-7-1 Stable Region Identifiers | **covered** | 1.00 | Source Region Addressing / Stable Region |
| REQ-7-2 SourceRegionNode Schema | **covered** | 1.00 | Source Region Addressing / SourceRegionN |
| REQ-7-3 VQP Assembly from SourceRegionNodes | **covered** | 1.00 | Source Region Addressing / VQP Assembly  |
| REQ-7-4 Document Addressability Requirements | **covered** | 1.00 | Source Region Addressing / Document Addr |
| REQ-8-1 Graph Invalidation Cascade | **covered** | 1.00 | Known Architectural Challenges / Graph I |
| REQ-8-2 Multi-Unit and Emergent Requirements | **covered** | 1.00 | Known Architectural Challenges / Multi-U |
| REQ-8-3 Conflict Resolution Economics (Retroacti | **covered** | 1.00 | Known Architectural Challenges / Conflic |
| REQ-8-4 VQP Size Limits and Evidence Decompositi | **covered** | 1.00 | Known Architectural Challenges / VQP Siz |
| REQ-8-5 DAG Cycle Detection and Requirements Ref | **covered** | 1.00 | Known Architectural Challenges / DAG Cyc |
| REQ-8-6 Data and Control Coupling Coverage (DCCC | **covered** | 1.00 | Known Architectural Challenges / Data an |
| REQ-8-7 Object Code Verification | **covered** | 1.00 | Known Architectural Challenges / Object  |
| REQ-1-4 Completeness Invariants | **partial** | 0.95 | Concept: Verification Compiler / The Art |

### Coverage Gaps and Improvement Suggestions

#### REQ-1-4 — Completeness Invariants
- **Verdict**: partial (confidence 0.95)
- **Gaps**:
  - The first completeness invariant regarding in-scope source code reachability from requirements via traces-to edges is cut off mid-sentence.
  - The invariant requiring every requirement to be linked to at least one code unit or child requirement is missing due to text truncation.
  - The invariant requiring every test result to be tied to a specific code version hash is missing from the invariants list (though 'version-tied' edges are defined earlier in the section).
  - The rationale linking orphan code and orphan requirements to DO-178C traceability failures and verification scope gaps is missing.
- **Suggestion**: Complete the truncated bulleted list under 'Completeness invariants' to explicitly state all three invariants and include the rationale regarding orphan artifacts and DO-178C traceability.

#### REQ-4-2 — Verification Readiness Metric (VRM) Formula
- **Verdict**: covered (confidence 0.95)
- **Gaps**:
  - Does not explicitly state that the score presentation includes a breakdown showing individual per-requirement C_v(i) values alongside the aggregate VRM and C_h for reviewers and certification bodies to inspect.
- **Suggestion**: Add a sentence noting that the dashboard presents a breakdown of aggregate VRM, C_h, and per-requirement C_v(i) values so reviewers and certification bodies can inspect coverage and completeness independently.

#### REQ-8-2 — Multi-Unit and Emergent Requirements
- **Verdict**: covered (confidence 1.00)
- **Gaps**:
  - Minor discrepancy in version numbering: the requirement specifies 'Stage 2 C-code prototype' whereas the whitepaper text says 'Stage 1 C-code prototype'.

---

## Type C — Orphan Detection

No orphan findings.
---

## Learnings for Whitepaper Feedback

These observations came from running the verification prototype on the whitepaper itself.
Each learning is a candidate addition or clarification to the whitepaper content.

### Whitepaper content gaps (from coverage analysis):
- **REQ-1-4**: Complete the truncated bulleted list under 'Completeness invariants' to explicitly state all three invariants and include the rationale regarding orphan artifacts and DO-178C traceability.

### Citation issues requiring whitepaper correction:
- **CLAIM-natural-language-specifications-are-ambiguous-imp** (SRC-requirements-engineering-nl-ambiguity): The cited source (Zave & Jackson, 1997) directly supports the claims regarding ambiguity and implicit domain assumptions
