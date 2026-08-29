# Open Questions For Agents And Builders

Use these questions to keep discussion exploratory. The package is meant to
start implementation experiments, not end them.

## Architecture

- What is the right unit of review for a given project: function, file, module,
  service, requirement, test, or hazard?
- Should the graph be stored in code, a database, an ALM tool, a graph database,
  or generated on demand?
- How much traceability should be manually curated versus proposed by a model and
  reviewed by a human?
- Which relationships must be explicit, and which can be derived?

## Evidence

- What counts as evidence for this domain?
- Which evidence needs source text, which needs test logs, and which needs tool
  summaries?
- How should stale evidence be detected?
- When should evidence block review entirely instead of merely reducing
  readiness?

## Model Use

- Which tasks are narrow enough for useful LLM pre-screening?
- Which tasks should be human-only?
- How should model disagreement with humans update future model use?
- Is one model enough, or should independent models challenge each other?

## Human Workflow

- How can the interface prevent humans from rubber-stamping model outputs?
- What should a human reviewer see before seeing a model verdict?
- What audit trail would a skeptical reviewer actually trust?
- How much review overhead is acceptable before the system stops helping?

## Metrics

- Is an aggregate readiness number useful, or does it create false confidence?
- Which gaps should be counts, bands, heat maps, or blocking findings?
- How should model suitability be shown separately from evidence completeness?
- What behavior should the metric incentivize?

## Boundaries

- Where does verification end and validation begin?
- Where does this idea become overkill?
- Where would it be actively dangerous to apply?
- What would have to be true before this could move beyond developmental use?

