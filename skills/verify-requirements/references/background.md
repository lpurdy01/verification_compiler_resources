# Background

AI made code, tests and reviews cheap to produce. It did not make them cheap to trust. The Verification Compiler is a
proposal for that gap: link requirements, code, tests and results in a graph, let a deterministic program walk the
graph and assemble a small evidence package for each question, let a model or a person answer that one question, and
keep the answer tied to the versions it was about.

| In the full proposal | In this skill |
|---|---|
| A typed graph of many kinds of artifact | One Markdown file of requirements and links |
| Deterministic traversal | `verify.py build` |
| A bounded Verification Query Package (VQP) | `verification/packages/ID.md` |
| An immutable evidence record | A line in `verification/records.jsonl` |
| Staleness carried along the graph | A hash per linked part; `verify.py status` |
| Readiness metrics, model accuracy profiles, tool qualification | Left out |

## Limits

- This is a development aid (Stage 1 of the proposal). It is not a certified or qualified process, and none of its
  output is certification evidence.
- A `pass` is a model's opinion of the evidence it saw. Models miss faults, and report faults that are not there.
- It checks code against requirements (verification). Whether they are the right requirements (validation) is for people.
- A count of passes says how much was reviewed. It is not a safety or quality score.
- Whether using it improves an agent's work has not been measured.

## Read more

- [The repository](https://github.com/lpurdy01/verification_compiler_resources), with its
  [boundaries](https://github.com/lpurdy01/verification_compiler_resources/blob/main/BOUNDARIES.md) and
  [concept map](https://github.com/lpurdy01/verification_compiler_resources/blob/main/CONCEPT_MAP.md)
- [The whitepaper](https://github.com/lpurdy01/verification_compiler_resources/blob/main/whitepaper/verification_compiler_whitepaper.md)

## Related work

Each part exists elsewhere, and a project that outgrows this skill should look there first.

- [Doorstop](https://github.com/doorstop-dev/doorstop) and [StrictDoc](https://github.com/strictdoc-project/strictdoc)
  manage requirements as text files. Doorstop marks a link suspect when its parent changes, as `stale` does here.
- [Spec Kit](https://github.com/github/spec-kit) and [OpenSpec](https://github.com/Fission-AI/OpenSpec) have an agent
  write a specification before the code.
- [Superpowers](https://github.com/obra/superpowers) has skills for review by a fresh agent and for checking before
  claiming that work is complete.
