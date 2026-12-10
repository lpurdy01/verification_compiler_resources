# Cofer & Miller — Formal Methods Case Studies for DO-333 (NASA/CR-2014-218244)

## Provenance

raw_url: https://ntrs.nasa.gov/citations/20140004055
summary_method: llm-from-url
method_note: quoted from the report PDF (pdftotext), read 9 Dec 2026 (sha256 51c075fa...4add40); the DO-333 standard itself was not read
summary_verified: true

## Source

D. Cofer and S. P. Miller (Rockwell Collins), Formal Methods Case Studies for DO-333, NASA/CR-2014-218244, April 2014. NASA NTRS 20140004055.

## Useful Claims

- The report works through the objectives of DO-333, the formal methods supplement to DO-178C, in case studies, and gives for each objective how it was met.
- PVS case study (high-level requirements, DO-333 Table FM.A-3): "Objective FM.A-3.10 Requirements formalization is correct. This objective is met through review to ensure that the formal statement of a requirement is a conservative representation of the informal requirement."
- Model-checking case study (low-level requirements, Table FM.A-4): "Objective FM.A-4.16 Requirements formalization is correct. This objective is met through review to ensure that the formal statement of a requirement is a conservative representation of the informal requirement."
- Abstract interpretation case study (source code, Table FM.A-5): "Objective FM.A-5.12 Requirements formalization is correct. This objective is met through tool qualification since the properties to be checked are implicit in the tool itself."

## Why It Matters

DO-333 names the step of checking that a formal statement is faithful to its English requirement as an objective, "Requirements formalization is correct", at three levels; in these case studies it is met by review at the two requirement levels and by tool qualification at source code level.
