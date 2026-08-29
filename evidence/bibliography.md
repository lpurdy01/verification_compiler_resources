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
- Reinpold et al., LLM requirements verification work: empirical support for
  bounded requirements-review tasks.
- Cobleigh, Giannakopoulou, and Pasareanu: assume-guarantee reasoning as formal
  decomposition precedent.
- Khot et al., decomposed prompting: broader support for breaking complex tasks
  into smaller calls.

So what: these sources support the architectural instinct to decompose the work
instead of giving an entire codebase or document corpus to one reviewer.

## LLM Reliability And Suitability

- MMLU-Pro and code benchmark comparisons: evidence that model accuracy is
  task-specific.
- Requirement-conformance overcorrection work: evidence that LLM review can have
  asymmetric error modes.
- VeriGuard: example of using formal or structured verification around
  LLM-generated code outputs.

So what: these sources motivate model suitability profiles, uncertainty, human
escalation, and the refusal to treat LLM output as certification authority.

## Human Factors And Automation Bias

- Mosier and Skitka NASA automation-bias work: evidence that automation can
  influence human decision quality, and that interface/process choices matter.

So what: if a human reviewer sees a model's "pass" too early, the model can
quietly shape the human decision. Evidence-first review exists to fight that.

## Regulatory AI Context

- EASA AI Roadmap 2.0.
- FAA Roadmap for Artificial Intelligence Safety Assurance.
- EUROCAE WG-114 / SAE G-34 ED-324/ARP6983.

So what: regulators are actively working on AI assurance questions. The
whitepaper is careful not to collapse AI-in-the-product guidance into
LLM-as-development-aid guidance.

