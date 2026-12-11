# Prototype Notes

The Stage 1 prototype applied the Verification Compiler idea to the whitepaper
itself.

This was intentionally self-referential:

- the whitepaper was treated as the artifact under review;
- the project requirements were treated as the requirements baseline;
- the source-to-claim matrix was treated as traceability evidence;
- bounded review packages were generated for citation support and requirement
  coverage;
- model review produced structured results;
- a report summarized coverage, citation support, and orphan findings.

## What It Demonstrates

- The concept can be converted into a graph-shaped review workflow.
- Requirements coverage can be checked against a prose artifact.
- Source-to-claim support can be reviewed as bounded work.
- The resulting report is more useful than an unstructured chat transcript.
- Running the process exposed concrete whitepaper gaps, which were then folded
  back into the paper.

## What It Does Not Demonstrate

- It does not prove the Verification Compiler works on a real codebase.
- It does not verify every primary source directly; much of the check operates
  on curated source notes, and a verdict is only as good as the note (see below).
- It does not check reference details (titles, authors, dates, identifiers) or
  sentences that cite nothing.
- It does not establish LLM accuracy for LLR-to-code or code-to-test review.
- It does not qualify any tool or model for certification use.
- It does not settle the best schema, storage layer, metric, UI, or workflow.

## The 9 November 2026 Rerun, and What the May Run Got Wrong

After the whitepaper's references and several claims were corrected in November
2026, the prototype was run again on the corrected paper as designed (one
bounded package per claim-source pair and per requirement), with Gemini 4 Argon
in place of Gemini 3.1 Pro Preview and the same scoring formula. Every verdict is
now recorded with the model, its reported version, the response id and the
SHA-256 of the package and prompt; the packages and the code changes are
published with them (`verification_run_2026-11-09/`). A model of another family
(GPT-6.1 Sol) answered the same citation packages beside it.

The prototype's VRM is 0.977, against 0.992 in May. In May the run passed every
citation, including the claim that display prompts reduce automation-related
errors, at confidence 1.00; the same research team's published results say the
prompts had no effect on commission errors. The package held a model-written
summary of the source that said otherwise, and the model agreed with the
summary. Given May's packages today, the newer Gemini model passes it again at
0.95. The run also passed claims whose sentences in the paper misread a benchmark
figure, cited an unsourced number and stated a finding backwards; those sentences
were not in its packages. The one verdict that now falls short (a citation that
supports two of the six problems listed under it) changed because its note was
corrected: the note now quotes the paper and also states that reading, and both
models repeated it. The verdict follows the package, whichever way the package
leans. The claim IDs are in `verification_report.md`.

A model's citation verdict says how well a claim agrees with the evidence it was
given; its confidence measures that agreement, not whether the claim is true. The
errors were found by reading the primary sources, which is the separation the
whitepaper itself draws between a model's verdict and a person's.

## The 9 December 2026 Run (Version 1.2)

Version 1.2 softened the section on LLMs as a new category (whether DO-330 applies
to a model depends on how its output is used), narrowed "no independence
requirement" at DAL C/D to verification independence, and added five sources. The
prototype was run on it with the same models, prompts and formula as in November
(`verification_run_2026-12-09/`). Its VRM is 0.979: the 34 citation packages of
November gave the same verdicts, and the five new ones passed. GPT-6.1 Sol answered
the same citation packages beside it.

The five passes say less than they seem to. The prompt cuts each section of the paper
to its first 1,500 characters, and none of the five packages reached the sentence that
cites its source; each pass says the matrix's wording agrees with the source note. The
sentences themselves were checked by reading the sources. The number is a record of
the run, not evidence that version 1.2 is right.

## Why Include It

The prototype is included because it shows the kind of artifact the video argues
for: not "the model said yes," but a structured record of what was checked, what
passed, what was partial, and what limitations remain.

