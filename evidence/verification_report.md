# Whitepaper Verification Report

Public package note: this report is evidence of a Stage 1 self-check. It is not
external certification, and it does not prove the concept works on a real
codebase. Its value is narrower: it shows that the whitepaper was checked
against its requirements and source-claim map using structured review packages.

Generated: 2026-11-09
Verification agent: `models/gemini-4-argon` (provider reports version `gemini-4-argon`)

---

## Verification Readiness Metric (VRM)

**VRM = 0.977** (0.0–1.0)

| Component | Score | Detail |
|---|---|---|
| Citation accuracy | 0.97 | 33/34 citations pass |
| Requirement coverage | 0.98 | 30 covered, 1 partial, 0 missing / 31 total |
| Orphan findings | — | 0 structural anomalies |

This is the prototype's VRM for a document: 0.5 × citation pass rate + 0.5 × requirement coverage (a partial counts 0.5). It is not the whitepaper's VRM formula (the mean of C_v(i) over requirements), which measures evidence completeness on a codebase.

---

## How This Run Was Done (9 Nov 2026)

- **What was checked:** the whitepaper with the November 2026 corrections (references, and the claims about display
  prompts, ED-324, EASA's proposal, overcorrection, MMLU-Pro, the code-benchmark gap, DO-178C object code
  verification and DCCC tools), against `requirements.md` and the rebuilt `source_to_claim_matrix.md`.
- **Packages:** the prototype's own design, unchanged: one bounded package per claim-source pair (34) and per
  requirement (31), built by graph traversal. Each package is hashed (SHA-256), and so is each prompt sent. The
  packages themselves are in `verification_run_2026-11-09/`, with May's.
- **Evidence in the packages:** the source notes behind the corrected claims now quote the primary source (NASA
  technical reports, arXiv full texts, the EASA NPA, the model card, EUROCAE's page, LDRA's white paper, Zave and
  Jackson), with where each quote is (`verification_run_2026-11-09/source_notes/`). The other notes are unchanged.
- **First model:** `models/gemini-4-argon` (Google Gemini API). May used Gemini 3.1 Pro Preview, so this is the same
  family's current model. Its verdicts are the ones the score counts. Same prompts and formula as May.
- **Second model:** `openai/gpt-6.1-sol` (OpenRouter) answered the same 34 citation packages with the same prompt, to
  show where a model of another family disagrees. It does not enter the score.
- **Control:** both models were also given May's 27 citation packages exactly as May built them.
- **Record:** every verdict, with model, provider-reported version, response id, token use, time and the two hashes,
  is in `verification_run_2026-11-09/results.jsonl`; input, code and prompt hashes in `manifest.json`; the changes
  made to the prototype for this run in `prototype.patch`. Cost: about $0.57 (Gemini) and $0.33 (OpenRouter).
- **Corrected during review:** a second reviewer checked the new notes' quotes against the sources on 9 Nov and found
  three notes wrong (an MMLU-Pro quote not as written; old figures and reversed labels left in the overcorrection
  note; a summary of Zave and Jackson that was not theirs). The notes were corrected, the three packages built again,
  and both models asked again. Their earlier verdicts stay in `results.jsonl`, marked superseded.
- **By hand:** every package either model did not pass, and every requirement not `covered`, was checked against the
  source or the paper's text (below). Reference details (titles, authors, years, identifiers) are outside what this
  prototype checks; a citation checker with no model in it checked the arXiv references: 1 of 7 flagged, 2603.00539,
  on two sentences that describe the whitepaper's own design rather than the paper, as before the corrections.

## May and Now, Side by Side

| | May 2026 | 9 Nov 2026 |
|---|---|---|
| Paper | before corrections | with corrections |
| Model giving the verdicts | Gemini 3.1 Pro Preview (no version or response ids recorded) | Gemini 4 Argon (recorded per verdict) |
| Citation packages | 27: all pass | 34: 33 pass, 1 uncertain |
| Requirement packages | 31: 30 covered, 1 partial (REQ-1-2) | 31: 30 covered, 1 partial (REQ-1-4) |
| **Prototype VRM** | **0.992** | **0.977** |
| Second model, citations | not run | GPT-6.1 Sol: 24 of 34 pass, 10 uncertain; with the first model's coverage, 0.845 |

The one uncertain verdict is the claim that natural-language specifications are ambiguous, implicit and subject to
drift, cited to Zave and Jackson and to Davis. May passed it at 1.00, and Gemini 4 Argon at 0.90, on a summary that
gave Zave and Jackson "four dark corners" that are not theirs. The corrected note quotes the paper and also states the
reviewer's reading: it supports the first two of the six problems the whitepaper lists under that citation, not the
rest ("code evolves faster than requirements documents" is not in it), and Davis was not read. Both models then marked
the claim uncertain, and their reasons repeat the note's. The score moved because the note changed, not because a
model found something. That sentence of the whitepaper was not changed in this correction.

## What the May Run Passed That Later Checks Found Wrong

These were found in November 2026 by the citation checker and by reading each primary source, not by this
prototype. The readers were AI agents (Claude models) working for the author.

- `CLAIM-accountability-effect-and-display-prompt-counterme` (source `SRC-mosier-automation-bias-nasa`): **pass,
  1.00**. The claim said display prompts "significantly reduce automation-related errors". The same research team's
  results say otherwise: being prompted to verify "had no impact on the number of commission errors" (Skitka, 1998),
  and bias persisted "despite display enhancements" (Mosier et al., 1998). The 1997 paper only planned the prompts.
  The package held a model-written summary of the source that said the prompts "improved verification behaviors",
  and the model agreed with the summary. Claim retired; replaced by
  `CLAIM-participants-who-saw-themselves-as-accountable-mad` and `CLAIM-display-prompts-to-verify-automated-directives-did`.
- `CLAIM-model-accuracy-is-task-specific-not-global` (`SRC-llm-task-specific-accuracy`): **pass, 1.00**. The claim
  checked was a title. The paper's sentence read MMLU-Pro's 16–33% as variance across domains (it is a drop against
  MMLU), credited the paper to a lab rather than its authors, and gave a 35–50 point code-benchmark gap with no
  source (it came from two blog posts). Now `CLAIM-model-accuracy-is-task-specific-not-global-accur` and
  `CLAIM-the-same-model-scores-45-69-percentage-points-lowe` (45–69 points, Anthropic's model card).
- `CLAIM-llms-systematically-flag-correct-code-as-non-compl` (`SRC-llm-overcorrection`): **pass, 1.00**. The
  matrix's wording was right, but the paper's two sentences on it (in "Concept" and "Related Work") had the
  comparison backwards. The package checked the matrix's wording; the paper's sentences were not in it, because
  each section is cut to 1,500 characters. Now `CLAIM-llms-systematically-overcorrect-in-requirement-con`.
- `CLAIM-regulatory-bodies-actively-engaging-with-ai-in-saf` and `CLAIM-regulatory-bodies-are-actively-engaging-with-ai-in`
  (`SRC-regulatory-ai-aviation-automotive`): **pass, 1.00** each, and fair as far as they go. But the paper also called
  ED-324/ARP6983 an established standard (it is a draft) and said no regulator had issued guidance (EASA proposed
  some in November 2025). No package held those sentences. Now `CLAIM-ed-324-arp6983-is-being-drafted-with-publication`
  and `CLAIM-no-regulator-has-adopted-guidance-specific-to-llm`.
- `CLAIM-natural-language-specifications-are-ambiguous-imp` (`SRC-requirements-engineering-nl-ambiguity`): **pass,
  1.00**, on a summary that gave Zave and Jackson "four dark corners" that are not the paper's. See above.
- `REQ-8-7` Object Code Verification: **covered, 1.00**, with "DO-178C Section 6.4.4.e" in both the paper and the
  requirement. There is no 6.4.4.e. A coverage verdict says the paper matches the requirement, not that either is true.
- Not checked at all, by design: reference details (three wrong titles or author lists, a missing Davis entry, a
  wrong date and ISBN), and sentences that cite nothing (the tool and DO-178C section claims).

**Control.** Given May's packages unchanged, Gemini 4 Argon passes all 27 again, the display-prompt claim at 0.95.
GPT-6.1 Sol passes 16 and marks 11 uncertain, the display-prompt claim among them: it saw that the summary reported
better verification behaviour, not fewer errors. Neither could see that the source says the prompts had no effect;
the summary was all they had.

**What this says about a single model's citation verdicts.** A verdict says how well a claim agrees with the evidence
in its package, and its confidence measures that agreement, not the truth: 1.00 in May and 0.95 from a newer model
today, on a claim the source contradicts. When a corrected note said a citation was loose, both models said so too,
in the note's words: the verdict follows the package, whichever way the package leans. A second model of another family disagreed more often, which helps
pick the packages a person should open; it also doubted claims that hold, and it did not find the real fault. The
faults were found by reading the primary sources. This is the whitepaper's own position: a model's verdict is a
development signal, and the authority is a person who checks the evidence.

## Verdicts Checked by Hand

Every citation package that either model did not pass.

| Claim | Source | Model said | Checked |
|---|---|---|---|
| `CLAIM-natural-language-specifications-are-ambiguous-imp` | `SRC-requirements-engineering-nl-ambiguity` | both: uncertain; supports two of six problems | Right (Zave and Jackson read; Davis not); the models repeat the note's reading. Open in the paper: the citation could move to the two bullets it supports. The matrix row still says verified |
| `CLAIM-display-prompts-to-verify-automated-directives-did` | `SRC-mosier-1998-teams-hfes` | second: "bias persisted" is weaker than "did not reduce" | Fair for this source alone; its abstract is the weaker support. The paper cites it beside Skitka (1998), whose text says it directly. Holds |
| `CLAIM-no-regulator-has-adopted-guidance-specific-to-llm` | `SRC-easa-npa-2025-07` | second: the NPA cannot show that no regulator has adopted guidance | Right: that half rests on a search on 5 Nov 2026 that found this proposal and no adopted guidance, not on the NPA. The matrix row joins two claims. The EASA half holds |
| `CLAIM-dccc-tools-such-as-vectorcast-coupling-ldra-and-r` | `SRC-dccc-tool-vendor-pages` | second: each vendor states a different part of the workflow | Fair: Vector says static, then run time; Rapita, generated "from the code" plus instrumentation; LDRA, "hybrid static & dynamic". The sentence is a fair summary of the three |
| `CLAIM-formal-verification-can-be-applied-as-a-post-proce` | `SRC-llm-veriguard` | second: VeriGuard verifies a synthesised policy and monitors actions | Right about the matrix row (VeriGuard's abstract). The paper lists VeriGuard as reference 15 but never cites it, so no sentence in the paper is wrong. Open; the matrix row is unchanged |
| `CLAIM-do-330-tool-qualification-requires-structured-obje` | `SRC-faa-ac-20-115d` | second: "should produce equivalent records" is a proposal, not the source's | Right about the matrix row's wording; the paper's DO-330 sentences hold. Open; the matrix row is unchanged |
| `CLAIM-human-reviewer-qualification-in-do-178c-is-informa` | `SRC-rierson-do178c` | second: a summary, not the cited passage | Read in Rierson: "DO-178C assumes the use of qualified and well-trained people ... Some authorities examine resumés and training history". Holds; "DO-330 is more rigorous" is the matrix's inference |
| `CLAIM-do-178c-independence-a-tool-s-may-be-used-to-ac` | `SRC-rierson-do178c` | second: the quotation is cut off before the cited words | Package limit: source notes are cut at 2,000 characters. The note quotes the definition in full. Holds |
| `CLAIM-decomposing-verification-into-bounded-task-specif` | `SRC-agent-decomposition-literature` | second: the experimental results are not in the package | Package limit; Reinpold's figures are in its own package, which both models passed |
| `CLAIM-traceability-link-requirements` | `SRC-nasa-std-8739-8b` | second: "bidirectional" and the other standards are not in the note | Package limit and a broad matrix row; the paper's sentence cites DO-178C sources for bidirectional traceability |

Requirement `REQ-1-4` came back partial because its package cut the section off at 4,000 characters, mid-list. The
paper states all three invariants (whitepaper lines 149–153). Holds.

## Limits of This Run

- The notes quoting the primary sources were written by a Claude model, the same family that found and wrote the
  corrections; a second reviewer checked the quotes against the sources (three notes corrected, above).
- Notes carry their writers' conclusions as well as quotes (the "So ..." lines), and a model can echo them; the one
  verdict that changed in this run did.
- Packages cut source notes at 2,000 characters and each paper section at 1,500 (3,000 in all), so the sentence that
  cites a source is often not in its package; four citation packages held no paper text at all.
- The score counts passes and ignores confidence and disagreement, so a second model's doubt cannot lower it.
- Sentences that cite nothing are not packaged; the corrected ones (DO-330 scope, TQL-5 and human review, Polarion)
  were checked by reading their sources on 5 Nov 2026. Requirement coverage was judged by one model only.
- The paper's Self-Verification Record section and version line were added after the run, and the run did not
  check them.

---

## Second Model on the Same Citation Packages

Second model: `openai/gpt-6.1-sol` (provider reports version `openai/gpt-6.1-sol`). It answered the same 34 Type A packages with the same prompt (package hashes identical).

Citation accuracy by the same formula: 0.71 (24/34 pass). The models gave different verdicts on 9 of 34 packages.

| Claim | Source | First model | Second model |
|---|---|---|---|
| CLAIM-dccc-tools-such-as-vectorcast-coupling-ldra-and-r | SRC-dccc-tool-vendor-pages | pass (0.98) | uncertain (0.87) |
| CLAIM-decomposing-verification-into-bounded-task-specif | SRC-agent-decomposition-literature | pass (0.95) | uncertain (0.88) |
| CLAIM-display-prompts-to-verify-automated-directives-did | SRC-mosier-1998-teams-hfes | pass (0.95) | uncertain (0.94) |
| CLAIM-do-178c-independence-a-tool-s-may-be-used-to-ac | SRC-rierson-do178c | pass (0.98) | uncertain (0.94) |
| CLAIM-do-330-tool-qualification-requires-structured-obje | SRC-faa-ac-20-115d | pass (0.95) | uncertain (0.95) |
| CLAIM-formal-verification-can-be-applied-as-a-post-proce | SRC-llm-veriguard | pass (0.95) | uncertain (0.92) |
| CLAIM-human-reviewer-qualification-in-do-178c-is-informa | SRC-rierson-do178c | pass (0.98) | uncertain (0.90) |
| CLAIM-no-regulator-has-adopted-guidance-specific-to-llm | SRC-easa-npa-2025-07 | pass (0.95) | uncertain (0.95) |
| CLAIM-traceability-link-requirements | SRC-nasa-std-8739-8b | pass (0.95) | uncertain (0.88) |

---

## Type A — Citation Verification Results

Total citations evaluated: 34

| VQP ID (short) | Claim | Source | Verdict | Conf | Misrep? | Package sha256 |
|---|---|---|---|---|---|---|
| natural-language-specifications-are-ambiguous-imp- | CLAIM-natural-language-specifi | SRC-requirements-eng | **uncertain** | 0.90 | YES | `e93d20feeb8f` |
| across-standards-families-evidence-objectives-and- | CLAIM-across-standards-familie | SRC-iec-62443-public | **pass** | 0.95 | no | `327ea9ee75f3` |
| across-standards-families-evidence-objectives-and- | CLAIM-across-standards-familie | SRC-iso-26262-public | **pass** | 0.98 | no | `6a15db442b08` |
| aerospace-quality-management-standardizes-coordina | CLAIM-aerospace-quality-manage | SRC-as9100-public-re | **pass** | 0.95 | no | `6b61b0f2e742` |
| at-software-level-a-do-178c-objective-a-7-9-6-4-ld | CLAIM-at-software-level-a-do-1 | SRC-ldra-object-code | **pass** | 0.99 | no | `fc79378160af` |
| certification-standards-require-demonstrable-evide | CLAIM-certification-standards- | SRC-beningo-embedded | **pass** | 0.95 | no | `5aa5e94d5882` |
| dccc-tools-such-as-vectorcast-coupling-ldra-and-r- | CLAIM-dccc-tools-such-as-vecto | SRC-dccc-tool-vendor | **pass** | 0.98 | no | `d58af456f306` |
| decomposing-verification-into-bounded-task-specif- | CLAIM-decomposing-verification | SRC-agent-decomposit | **pass** | 0.95 | no | `caa86c32105f` |
| decomposing-verification-into-bounded-task-specif- | CLAIM-decomposing-verification | SRC-reinpold-require | **pass** | 0.98 | no | `0a3d806ebdd5` |
| display-prompts-to-verify-automated-directives-did | CLAIM-display-prompts-to-verif | SRC-mosier-1998-team | **pass** | 0.95 | no | `faea2719e987` |
| display-prompts-to-verify-automated-directives-did | CLAIM-display-prompts-to-verif | SRC-skitka-1998-deci | **pass** | 0.98 | no | `65c03f9a45b6` |
| do-178c-independence-a-tool-s-may-be-used-to-ac-ri | CLAIM-do-178c-independence-a-t | SRC-rierson-do178c | **pass** | 0.98 | no | `62686025333a` |
| do-330-tool-qualification-requires-structured-obje | CLAIM-do-330-tool-qualificatio | SRC-faa-ac-20-115d | **pass** | 0.95 | no | `5e0cdda46abd` |
| ed-324-arp6983-is-being-drafted-with-publication-e | CLAIM-ed-324-arp6983-is-being- | SRC-eurocae-wg114-ed | **pass** | 0.98 | no | `9aacad4633d3` |
| evidence-and-auditability-requirements-npr-7150-2d | CLAIM-evidence-and-auditabilit | SRC-npr-7150-2d | **pass** | 0.95 | no | `386d4df14030` |
| formal-verification-can-be-applied-as-a-post-proce | CLAIM-formal-verification-can- | SRC-llm-veriguard | **pass** | 0.95 | no | `b5aac936703e` |
| human-reviewer-qualification-in-do-178c-is-informa | CLAIM-human-reviewer-qualifica | SRC-rierson-do178c | **pass** | 0.98 | no | `34bb69fa3963` |
| llms-systematically-overcorrect-in-requirement-con | CLAIM-llms-systematically-over | SRC-llm-overcorrecti | **pass** | 1.00 | no | `494d203c3004` |
| model-accuracy-is-task-specific-not-global-accur-l | CLAIM-model-accuracy-is-task-s | SRC-llm-task-specifi | **pass** | 0.98 | no | `6c0c62c50444` |
| model-adaptability-is-strong-within-context-but-do | CLAIM-model-adaptability-is-st | SRC-amodei-adaptabil | **pass** | 0.95 | no | `f3f3189b026a` |
| model-units-need-task-specific-qualification-nasa- | CLAIM-model-units-need-task-sp | SRC-nasa-jacklin-do1 | **pass** | 0.95 | no | `d1106f51031d` |
| model-units-need-task-specific-qualification-riers | CLAIM-model-units-need-task-sp | SRC-rierson-do178c | **pass** | 0.95 | no | `ac885d7e22cf` |
| no-regulator-has-adopted-guidance-specific-to-llm- | CLAIM-no-regulator-has-adopted | SRC-easa-npa-2025-07 | **pass** | 0.95 | no | `b41b41b8ba84` |
| participants-who-saw-themselves-as-accountable-mad | CLAIM-participants-who-saw-the | SRC-mosier-automatio | **pass** | 0.98 | no | `a02ed807dd0c` |
| regulatory-bodies-actively-engaging-with-ai-in-saf | CLAIM-regulatory-bodies-active | SRC-regulatory-ai-av | **pass** | 0.95 | no | `565aa6f6647c` |
| regulatory-bodies-are-actively-engaging-with-ai-in | CLAIM-regulatory-bodies-are-ac | SRC-regulatory-ai-av | **pass** | 1.00 | no | `dd97d94c9907` |
| safety-critical-verification-depends-on-traceabili | CLAIM-safety-critical-verifica | SRC-nasa-jacklin-do1 | **pass** | 0.95 | no | `a4ee85a87d0d` |
| safety-critical-verification-depends-on-traceabili | CLAIM-safety-critical-verifica | SRC-nasa-std-8739-8b | **pass** | 0.95 | no | `ac7c5cdfa6af` |
| safety-critical-verification-depends-on-traceabili | CLAIM-safety-critical-verifica | SRC-rierson-do178c | **pass** | 0.95 | no | `4da8e9faaf36` |
| the-same-model-scores-45-69-percentage-points-lowe | CLAIM-the-same-model-scores-45 | SRC-anthropic-model- | **pass** | 0.98 | no | `5379a2598656` |
| traceability-link-requirements-nasa-std-8739-8b | CLAIM-traceability-link-requir | SRC-nasa-std-8739-8b | **pass** | 0.95 | no | `42ebef5b21b8` |
| verification-of-large-systems-decomposes-into-boun | CLAIM-verification-of-large-sy | SRC-cobleigh-assume- | **pass** | 0.95 | no | `856bdb95b878` |
| verification-requires-objective-satisfaction-and-l | CLAIM-verification-requires-ob | SRC-faa-ac-20-115d | **pass** | 0.95 | no | `adccb2149fdd` |
| verification-requires-review-analysis-and-test-rie | CLAIM-verification-requires-re | SRC-rierson-do178c | **pass** | 0.98 | no | `52cf0d1c1d7f` |

### Citation Details (issues only)

#### CLAIM-natural-language-specifications-are-ambiguous-imp
- **Verdict**: uncertain (confidence 0.90)
- **Source**: SRC-requirements-engineering-nl-ambiguity
- **What source says**: Zave & Jackson (1997) discuss how natural-language terms in requirements engineering are fraught with subtleties and ambiguities, and emphasize the necessity of explicitly articulating domain knowledge to refine requirements into specifications. According to the source note, they do not address code evolving faster than requirements (drift), and the co-cited Davis (1993) textbook was not verified.
- **Rationale**: The provided source summary explicitly states that Zave & Jackson (1997) support only the first two points (ambiguity and implicit domain assumptions) and do not discuss specification drift (code evolving faster than requirements documents). Furthermore, the whitepaper attaches a six-bullet list of problems to the citation [Zave & Jackson, 1997; Davis, 1993], and the source note admits Davis (1993) was not read. Thus, the sources only partially support the claim and the broader list of problems in the text.
- **Misrepresentation**: The whitepaper cites Zave & Jackson (1997) and Davis (1993) to support a claim about 'drift' (code evolving faster than requirements documents) as well as three additional bullets (incomplete verification evidence, divergent reviewer interpretations, disconnected compliance artifacts) that are not covered by Zave & Jackson, while Davis (1993) was not actually checked.
- **Scope caveat**: The source note only verifies Zave & Jackson (1997) for ambiguity and implicit domain assumptions, leaving 'drift' and other listed problems unsupported by the verified material.

---

## Type B — Requirement Coverage Results

Total requirements evaluated: 31

| Requirement | Verdict | Conf | Best Section |
|---|---|---|---|
| REQ-1-1 Node Types | **covered** | 1.00 | Concept: Verification Compiler / The Art |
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
| REQ-4-2 Verification Readiness Metric (VRM) Form | **covered** | 0.98 | Concept: Verification Compiler / Verific |
| REQ-4-3 Model Accuracy Profile and Model Suitabi | **covered** | 0.98 | Concept: Verification Compiler / Verific |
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
| REQ-8-5 DAG Cycle Detection and Requirements Ref | **covered** | 1.00 | Concept: Verification Compiler / The Art |
| REQ-8-6 Data and Control Coupling Coverage (DCCC | **covered** | 1.00 | Known Architectural Challenges / Data an |
| REQ-8-7 Object Code Verification | **covered** | 1.00 | Known Architectural Challenges / Object  |
| REQ-1-4 Completeness Invariants | **partial** | 0.95 | Concept: Verification Compiler / The Art |

### Coverage Gaps and Improvement Suggestions

#### REQ-1-4 — Completeness Invariants
- **Verdict**: partial (confidence 0.95)
- **Gaps**:
  - The explicit invariant that every in-scope source code unit must be reachable from at least one requirement via traces-to edges is cut off mid-sentence.
  - The invariant that every requirement must be linked to at least one code unit or child requirement is missing from the truncated list.
  - The invariant that every test result must be tied to a specific code version hash is described as a graph edge/attribute property earlier in the section, but is missing from the truncated completeness invariants list.
  - The rationale connecting orphan code and orphan requirements to DO-178C traceability failures is omitted.
- **Suggestion**: Ensure the truncated 'Completeness invariants' bullet list is completed in the text to explicitly state all three invariants and their connection to DO-178C traceability.

#### REQ-4-2 — Verification Readiness Metric (VRM) Formula
- **Verdict**: covered (confidence 0.98)
- **Gaps**:
  - Does not explicitly state that the dashboard presents a breakdown of per-requirement C_v(i) values alongside aggregate VRM and C_h for inspection by human reviewers and certification bodies.
- **Suggestion**: Mention that the dashboard surfaces per-requirement C_v(i) breakdowns alongside the aggregate VRM and C_h scores for reviewer and certification body inspection.

---

## Type C — Orphan Detection

No orphan findings.
---

## Learnings for Whitepaper Feedback

These observations came from running the verification prototype on the whitepaper itself.
Each learning is a candidate addition or clarification to the whitepaper content.

### Whitepaper content gaps (from coverage analysis):
- **REQ-1-4**: Ensure the truncated 'Completeness invariants' bullet list is completed in the text to explicitly state all three invariants and their connection to DO-178C traceability.

### Citation issues requiring whitepaper correction:
- **CLAIM-natural-language-specifications-are-ambiguous-imp** (SRC-requirements-engineering-nl-ambiguity): The provided source summary explicitly states that Zave & Jackson (1997) support only the first two points (ambiguity an
