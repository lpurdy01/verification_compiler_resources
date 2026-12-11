# Liu et al. — Qualification Considerations of Machine Learning Based Tools for Avionics System Development (DASC 2025)

## Provenance

raw_url: https://doi.org/10.1109/DASC66011.2025.11257209
summary_method: llm-from-url
method_note: quoted from the paper PDF (loonwerks.com/publications/pdf/liu2025dasc.pdf), read 21 Nov and 9 Dec 2026 (sha256 8eea244b...05d14f4); venue, authors and pages confirmed from the DOI record, 9 Dec 2026
summary_verified: true

## Source

C. Liu, H. Herencia-Zapana, S. Nagel, K. Ford, and D. Cofer (Collins Aerospace), "Qualification Considerations of Machine Learning Based Tools for Avionics System Development," 2025 AIAA DATC/IEEE 44th Digital Avionics Systems Conference (DASC), Sep. 2025, pp. 1-8.

## Useful Claims

- Qualification under DO-178C is required if "the tool is used to eliminate, reduce, or automate a software life cycle process" and "the tool's output is not subsequently verified".
- LLM-based code generation "would not need to be qualified if its generated code is subject to manual review".
- TQL-5 "imposes no requirements on tool development process"; "Since the objectives are focused solely on tool usage, the tool may be treated as a “black box” by the applicant."
- On non-determinism: "For tool qualification purposes, we propose to require the ML model to be completely deterministic." With the temperature set to a low value (e.g., zero), "the model behaves deterministically".
- Conclusion: "Low-criticality (e.g., TQL-5) ML-based tools can be qualified with the existing DO-330 framework." The case study is an object-detection display-test tool at TQL-5; no LLM is qualified.

## Why It Matters

Peer-reviewed work from an avionics supplier treats ML-based tools, LLMs included, as tools within DO-330, and argues TQL-5 qualification as a black box is possible if the model is run deterministically.
