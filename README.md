# Verification Compiler Resources

Companion repository for the video **The Compiler For Trust**.

## Read First

Start with the whitepaper:

- [PDF](whitepaper/verification_compiler_whitepaper.pdf) - preferred human entry
- [Markdown](whitepaper/verification_compiler_whitepaper.md) - best for GitHub
  browsing and agent context
- [HTML](whitepaper/verification_compiler_whitepaper.html) - browser export

For coding assistants, start with [FOR_AGENTS.md](FOR_AGENTS.md).

## So What?

AI made generating code, tests, docs, and reviews cheap. It did not make
trusting them cheap.

The Verification Compiler is a proposal for turning that trust bottleneck into
an evidence problem: trace the artifacts, assemble bounded review packages, let
models help during development, and preserve review results in a form humans can
inspect.

## What Is In This Repo?

- [CONCEPT_MAP.md](CONCEPT_MAP.md): the core mental model in one page.
- [BOUNDARIES.md](BOUNDARIES.md): what this is, what this is not, and what not
  to overclaim.
- [evidence/](evidence/): requirements, claim traceability, and the
  self-verification prototype report.
- [agent_resources/](agent_resources/): compact context for agents that should
  discuss, critique, or adapt the idea without copying a fixed schema.
- [LINKS.md](LINKS.md): stable entry-point links for video descriptions,
  LinkedIn posts, and agent handoffs.
- [PUBLISHING_NOTES.md](PUBLISHING_NOTES.md): notes for turning this folder into
  the public repository.

## Important Boundary

This is not "trust the AI." It is "make the evidence inspectable enough that
humans can decide what to trust." It is a research package, not a certified
method, finished product, safety score, or prescribed implementation schema.

## License

Unless otherwise noted, this repository is licensed under
[CC BY 4.0](LICENSE.md).
