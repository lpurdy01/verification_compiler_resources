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
