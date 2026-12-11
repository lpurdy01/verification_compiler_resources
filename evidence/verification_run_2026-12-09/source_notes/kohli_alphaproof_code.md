# Kohli & Chaudhuri (Google DeepMind) — Introducing AlphaProof Code

## Provenance

raw_url: https://deepmind.google/blog/introducing-alphaproof-code/
summary_method: llm-from-url
method_note: quoted from the page, read 1 and 9 Dec 2026; the technical paper was not read
summary_verified: true

## Source

P. Kohli and S. Chaudhuri, "Introducing AlphaProof Code: a breakthrough in verifying complex software at depth," Google DeepMind blog, 10 Nov 2026.

## Useful Claims

- "our researchers collaborated with a mix of models to translate Signal's security goals into formal mathematical specifications, with human experts reviewing every one. From there, agents powered by Gemini Carbon did the proofs, generating over six million lines of Lean".
- "Our agents went further, proving that the compiled code fulfills the key security properties ... down to the exact code running on devices."
- "Every proof is checked by Lean to verify the agents' work."
- Two real, previously fixed bugs were reintroduced into an isolated copy; "In both cases, the system produced a machine-checked proof that the buggy version was insecure."

## Why It Matters

Models write machine-checked proofs about the compiled code underlying the Signal protocol; people review the specifications, not the proofs or the code.
