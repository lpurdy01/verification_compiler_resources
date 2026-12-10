# Lucas et al. (Anthropic with Theorem) — LLMs are making formal software verification feasible at a much larger scale

## Provenance

raw_url: https://www.anthropic.com/research/formal-verification
summary_method: llm-from-url
method_note: quoted from the page, read 1 and 9 Dec 2026
summary_verified: true

## Source

K. Lucas et al. (Anthropic Frontier Red Team, with Theorem), "LLMs are making formal software verification feasible at a much larger scale," Anthropic, 22 Oct 2026.

## Useful Claims

- "Over the span of a few weeks, Claude successfully patched the bugs it found and then proved that there are no crashes on any input (up to 64 MB) for 239 entry points across 123 different OSS-Fuzz libraries. These proofs operate on the compiled RISC-V instructions (i.e., executable binaries)."
- The proofs "assume that the program runs as a single-threaded static binary with a fixed memory budget on a RISC-V CPU using Linux OS."
- "This executable, along with Theorem's RISC-V and OS formal semantics and the desired no-crash property, mechanically yield a specification the proof must satisfy. Claude writes the proof; the Rocq kernel checks it against the specification."
- "To find all the bugs that would've been surfaced by a fuzz test, we turned the fuzz test into a spec defined over the compiled RISC-V instructions."
- What must be trusted: the RISC-V and Linux process semantics, the theorem statements, and the Rocq checker. Embedded systems and certification are not discussed.

## Why It Matters

A model writes machine-checked proofs about compiled code at scale; the checker, not the model, decides, and the specifications are generated from tests that already existed rather than reviewed by people.
