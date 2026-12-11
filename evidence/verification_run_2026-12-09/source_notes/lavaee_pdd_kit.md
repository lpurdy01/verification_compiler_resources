# Lavaee & Philipose (Microsoft Research) — Formally verifying agent-written full-stack web apps with PDD Kit

## Provenance

raw_url: https://www.microsoft.com/en-us/research/blog/formally-verifying-agent-written-full-stack-web-apps-with-pdd-kit/
summary_method: llm-from-url
method_note: quoted from the page, read 1 and 9 Dec 2026
summary_verified: true

## Source

A. Lavaee and M. Philipose, "Formally verifying agent-written full-stack web apps with PDD Kit," Microsoft Research Blog, 5 Nov 2026.

## Useful Claims

- The coding agent writes the proof: "the coding agent writes the proof and Verus checks every step of it." Verus is "a proof language for Rust".
- PDD Kit records the team's answers in an intent artifact that is converted into formal specifications: "The intent artifact is what the team reviews." "The spec is what the proof is held to, so that's what people review."
- "The developer reviewed the intent and never read the generated code line-by-line."
- Demo: a Rust web app of "about 5,000 lines of Rust"; its login logic was verified.
- "A proof covers its spec and says nothing about requirements outside it."

## Why It Matters

An agent writes code and its machine-checked proof; people review the plain-language intent the specification is derived from, not the code.
