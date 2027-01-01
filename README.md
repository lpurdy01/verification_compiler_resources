# Verification Compiler Resources

Companion repository for the video **The Compiler For Trust**.

## Read First

Start with the whitepaper:

- [PDF](whitepaper/verification_compiler_whitepaper.pdf) - preferred human entry
- [Markdown](whitepaper/verification_compiler_whitepaper.md) - best for GitHub
  browsing and agent context
- [HTML](whitepaper/verification_compiler_whitepaper.html) - browser export

For coding assistants, start with [FOR_AGENTS.md](FOR_AGENTS.md).

To try the idea on your own project, add the [verify-requirements skill](skills/README.md) to your coding agent, or
paste its one-file version into a chat.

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
- [skills/](skills/): a short, working form of the idea for coding agents and chats,
  with a script and a worked example.
- [LINKS.md](LINKS.md): stable entry-point links for video descriptions,
  LinkedIn posts, and agent handoffs.

## Important Boundary

This is not "trust the AI." It is "make the evidence inspectable enough that
humans can decide what to trust." It is a research package, not a certified
method, finished product, safety score, or prescribed implementation schema.

## License

Unless otherwise noted, this repository is licensed under
[MIT](LICENSE).
