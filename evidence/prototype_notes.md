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
  on curated source notes.
- It does not establish LLM accuracy for LLR-to-code or code-to-test review.
- It does not qualify any tool or model for certification use.
- It does not settle the best schema, storage layer, metric, UI, or workflow.

## Why Include It

The prototype is included because it shows the kind of artifact the video argues
for: not "the model said yes," but a structured record of what was checked, what
passed, what was partial, and what limitations remain.

