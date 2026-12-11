# Bibliography And Source Families

This is a guided bibliography for the companion package. The whitepaper contains
the formal reference list; this page explains why each source family matters.

## Safety-Critical Software And Assurance

- FAA AC 20-115D: public FAA guidance recognizing DO-178C/DO-330 and related
  assurance material.
- NASA Jacklin DO-178C/DO-278A overview: public NASA explanation of the
  certification context and companion documents.
- NASA-STD-8739.8B and NPR 7150.2D: public NASA software assurance and software
  engineering requirements.
- Rierson, *Developing Safety-Critical Software*: practical DO-178C-oriented
  secondary source used for verification, traceability, independence, and tool
  qualification concepts.

- LDRA's white paper on object code verification, which quotes DO-178C
  objective A-7 #9 and activity 6.4.4.2.b; Rapita's, Vector's and LDRA's pages
  on data and control coupling tools. Secondary and vendor sources for the
  whitepaper's Known Architectural Challenges, which cite no reference there.

- Cofer and Miller, *Formal Methods Case Studies for DO-333* (NASA/CR-2014-218244,
  2014): how DO-333's objective "Requirements formalization is correct"
  (FM.A-3.10, FM.A-4.16, FM.A-5.12) was met in worked case studies: by review
  that the formal statement is a conservative representation of the English
  requirement at the two requirement levels, by tool qualification at source code
  level.

So what: these sources ground the whitepaper's claim that serious software
verification is an evidence and traceability discipline, not just test execution.

## Standards Context

- DO-178C / DO-330: aviation software assurance and tool qualification context.
- ISO 26262: automotive functional safety context.
- IEC 62443: industrial automation and control-system security context.
- AS9100: aerospace quality-management context and coordination analogy.

So what: the whitepaper uses these as evidence families with different levels of
directness. Licensed standards are not reproduced in this package.

## Requirements And Decomposition

- Zave and Jackson, "Four Dark Corners of Requirements Engineering": natural
  language requirements ambiguity and drift.
- Davis, *Software Requirements: Objects, Functions, and States* (1993):
  ambiguity and incompleteness as defects of natural-language requirements.
- Reinpold et al., LLM requirements verification work: empirical support for
  bounded requirements-review tasks.
- Cobleigh, Giannakopoulou, and Pasareanu: assume-guarantee reasoning as formal
  decomposition precedent.
- Khot et al., decomposed prompting: broader support for breaking complex tasks
  into smaller calls.

So what: these sources support the architectural instinct to decompose the work
instead of giving an entire codebase or document corpus to one reviewer.

## LLM Reliability And Suitability

- MMLU-Pro (Wang et al., 2024): accuracy drops by 16–33% from MMLU to the
  harder MMLU-Pro, and Engineering and Law consistently score lower than other
  subjects. Evidence that model accuracy is task-specific.
- Anthropic's October 2024 model card addendum: the same model scores 45–69
  percentage points lower on SWE-bench Verified than on HumanEval. A vendor's
  self-reported results for its own models; the DeepSeek-V3 report is an
  alternative from another vendor.
- Requirement-conformance overcorrection work (Jin and Chen, 2026): models
  reject correct code more often than they accept buggy code in 42 of the 45
  model, benchmark and prompt combinations tested, and more so when asked to
  explain and propose a fix.
- VeriGuard: example of using formal or structured verification around
  LLM-generated code outputs.

So what: these sources motivate model suitability profiles, uncertainty, human
escalation, and the refusal to treat LLM output as certification authority.

## Machine-Checked Proofs Written By Models

- Lucas et al. (Anthropic with Theorem, Oct. 2026): Claude wrote Rocq proofs that
  239 fuzz-test entry points across 123 OSS-Fuzz libraries, compiled to RISC-V
  and with the bugs found patched, do not crash on any input up to 64 MB; the
  specifications are generated mechanically from the existing fuzz tests.
- Kohli and Chaudhuri (Google DeepMind, Nov. 2026): Lean-checked proofs that the
  compiled code underlying the Signal protocol meets key security properties,
  against specifications that human experts reviewed one by one; the agents
  flagged about one percent of the codebase for a person's second look.
- Lavaee and Philipose (Microsoft Research, Nov. 2026): PDD Kit has a coding
  agent write Rust code and its Verus proof; the team reviews the plain-language
  intent the specification comes from, not the generated code.

So what: a second way to use models in verification, which the whitepaper does
not take: the model writes a proof and a checker decides, so the model's accuracy
is not what soundness rests on. What people review moves to the specification.
None of the three concerns embedded control software or claims certification
credit.

## Human Factors And Automation Bias

- Mosier, Skitka and colleagues, NASA automation-bias work (1996, 1997): pilots
  and students who saw themselves as accountable made significantly fewer
  automation-related errors in simulated flight tasks.
- Skitka (1998, NASA final report) and Mosier et al. (HFES, 1998): the same
  team's later results. A display prompt to verify automated directives did not
  reduce commission errors.

So what: if a human reviewer sees a model's "pass" too early, the model can
quietly shape the human decision. Canary queries draw on the accountability
finding. Evidence-first review, which locks the reviewer's verdict before the
model's is shown, goes further than a display prompt; that research did not test
it, and Stage 2 has to.

## Regulatory AI Context

- EASA AI Roadmap 2.0.
- FAA Roadmap for Artificial Intelligence Safety Assurance.
- EUROCAE WG-114 / SAE G-34 ED-324/ARP6983: a draft, publication targeted for
  the end of 2026, for ML embedded in certified products, up to DAL C in its
  first issue.
- EASA NPA 2025-07 (B), November 2025: a proposal that would place AI-based
  verification tools at TQL-5 (hazard contributions H3 and H4) and leave tools
  that verify AI-generated artefacts outside its scope unless a human
  independently verifies every output.

- Liu et al. (Collins Aerospace, DASC 2025): DO-178C's tool qualification test
  turns on how a tool's output is used; an ML-based tool whose output is not
  verified can be qualified at TQL-5 as a black box if the model is run
  deterministically. No LLM is qualified in the paper; its case study is an
  object-detection test tool.

So what: regulators are actively working on AI assurance questions. The
whitepaper is careful not to collapse AI-in-the-product guidance into
LLM-as-development-aid guidance.

## Changed on 2026-11-09

The whitepaper's reference list was corrected (TraceLLM, Graph-RAG and MMLU-Pro
titles and authors; ED-324 cited as a draft; Amodei interview dated Feb. 13,
2026; Rierson's ISBN) and gained Anthropic 2024, Davis 1993, EASA NPA 2025-07,
Mosier et al. 1998 and Skitka 1998. Two claims changed with it: display prompts
are no longer cited as an effective countermeasure, and the code-benchmark gap is
45–69 points with a source, not 35–50 without one. `verification_report.md` says
what the May self-check passed that these corrections show was wrong.

## Changed on 2026-12-09 (version 1.2)

Section "LLMs as a New Category" no longer says language models are not DO-330
tools: whether DO-330 applies depends on how a model's output is used (Liu et al.
2025 added). "No independence requirement" at DAL C/D now reads "no
verification-independence requirement": some quality assurance objectives at C
and D still need independence. Related Work gained the three proof results and
DO-333's formalization objective (Cofer and Miller 2014). The prototype was run
again on version 1.2; see `verification_report.md`.
