# Concept Map

## So What?

The Verification Compiler is not mainly a model trick. It is a way to organize
verification work so that people and models can operate on bounded, inspectable
pieces of evidence.

## Core Loop

```text
requirements and artifacts
        -> traceable artifact graph
        -> bounded review package
        -> model or human review
        -> immutable evidence record
        -> readiness / gap view
```

## Key Concepts

### Verification As Evidence Production

Verification is not just running tests. It is producing records that show what
was checked, against which requirement, with which artifact version, by whom or
what, and with what result.

So what: a chat transcript is not enough. The output needs provenance.

### Traceability

Traceability is the maintained relationship between requirements, code, tests,
results, source documents, and review records.

So what: without traceability, a reviewer cannot tell whether every requirement
and artifact was actually considered.

### Artifact Graph

The artifact graph is the working memory of the system. It records the relevant
artifacts and the relationships among them.

So what: the graph lets review packages be assembled mechanically instead of by
manual scavenger hunt.

### Bounded Review Packages

A bounded review package contains only the evidence needed for one review
question: the relevant requirement chain, artifact, test evidence, source
regions, and instructions.

So what: smaller, well-formed questions are more reviewable than giant context
dumps.

### Dual-Mode Review

The same package can be reviewed by a model during development or by a human
where authority matters.

So what: LLMs can help find gaps early without becoming the final certifier.

### Verification Readiness

Readiness means the evidence surface is more or less complete, current, and
reviewed. It does not mean the system is safe.

So what: the metric should point to gaps, not replace judgment.

### Units Of Intelligence

Humans, models, tools, teams, and organizations can all be treated as limited
review units with different capacity, accuracy, specialization, adaptability,
reviewability, and qualification.

So what: the architecture should route work according to what each unit can
reliably do.

## Useful Tensions

- More structure improves auditability, but too much structure can freeze bad
  assumptions.
- Model review can speed up feedback, but can also create automation bias.
- A graph can show coverage, but coverage is not validation.
- A readiness number is convenient, but it can become dangerous if treated as a
  safety score.
- A prototype needs concrete choices, but the public package should leave room
  for better choices.

## Best Follow-Up Reads

- [whitepaper/verification_compiler_whitepaper.pdf](whitepaper/verification_compiler_whitepaper.pdf)
- [BOUNDARIES.md](BOUNDARIES.md)
- [evidence/claim_support_summary.md](evidence/claim_support_summary.md)
- [agent_resources/open_questions.md](agent_resources/open_questions.md)

