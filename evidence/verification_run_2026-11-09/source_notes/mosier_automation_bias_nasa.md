# Mosier & Skitka — Automation Bias and Countermeasures (NASA, 1996–1997)

## Provenance

raw_url: https://ntrs.nasa.gov/citations/20020041010 ; https://ntrs.nasa.gov/citations/20020043049
summary_method: llm-from-url
method_note: quoted from the NTRS records and abstracts, read 5 Nov 2026
summary_verified: true
revision: 2026-11-09. The earlier version of this note (an LLM summary from the URL) said display prompts "improved verification behaviors". The 1997 paper reports no such result; it only plans the prompts. That sentence is removed.

## Useful Claims

- 1996 (NTRS 20020041010, Mosier, Skitka, Burdick, Heers, Rosekind, "Decision Making in a High-Tech World: Automation Bias and Countermeasures"): "Students ... and commercial pilots ... performed simulated flight tasks". Participants who "perceived themselves as accountable ... committed significantly fewer automation-related errors". The finding is about perceived accountability, measured in simulated flight tasks.
- 1997 (NTRS 20020043049, Mosier, Skitka, Dunbar, McDonnell, Rosekind, "Automation Bias and Countermeasures in Flight Crews", International Symposium on Aviation Psychology, Columbus OH, April 1997): describes a planned study. "The second manipulation will consist of display prompts ... We anticipate that these manipulations will ameliorate automation bias." It reports no result on display prompts.
- Neither paper tests withholding an automated verdict until the human has given their own (evidence-first presentation).
- The display-prompt results were published later by the same team and were negative: see the source notes skitka_1998_decision_aid and mosier_1998_teams_hfes.

## Key Ideas

- Automation bias: errors made when decision makers rely on automated cues as a heuristic in place of vigilant information seeking. Two failure modes: commission (acting on a wrong automated directive) and omission (missing a problem the automation did not flag).
- The accountability finding supports canary queries (reviewers know their vigilance is checked). It does not by itself show that canary queries work in software review.

## Why It Matters

Human-factors basis for REQ-6.1 (automation bias mitigation). Only the accountability half of the original pairing is supported by a reported result.
