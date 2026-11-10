# Data and control coupling (DCCC) tools — vendor pages

## Provenance

raw_url: https://rapitasystems.com/products/rapicoupling ; https://www.vector.com (VectorCAST/Coupling) ; https://ldra.com
summary_method: llm-from-url
method_note: Rapita quoted from its product page (read 9 Nov 2026); Vector and LDRA wording from their product pages (read 5 Nov 2026)
summary_verified: true

## Useful Claims

- Rapita: "RapiCoupling is a new software verification tool being developed by Rapita Systems to support data coupling and control coupling (DCCC) analysis for DO-178C and ISO 26262 software." The page offers "RapiCoupling Preview".
- Rapita: "Couplings can be generated automatically from the code and architecture, or added manually/programmatically." "RapiCoupling applies instrumentation to the code, so when tests are run, results are collected and a report is generated."
- Vector: VectorCAST/Coupling works by "identifying couples through static analysis, then verifying them at run time".
- LDRA describes its DCCC method as "a patented hybrid static & dynamic approach".
- So these tools identify coupling paths statically and confirm them with instrumented test runs; RapiCoupling is in preview.

## Why It Matters

Grounds the whitepaper's description of DCCC tools whose reports the Verification Compiler would consume as integration-level evidence.
