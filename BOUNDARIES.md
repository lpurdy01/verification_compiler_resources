# Boundaries

## What This Is

This is a Stage 1 research and discussion package for the Verification Compiler:
a proposal for structuring verification work as traceable evidence production.

It is meant to help humans and agents discuss:

- where verification debt appears in AI-assisted software work;
- how requirements, code, tests, sources, and review records might be connected;
- how bounded review packages could make model review more useful;
- where human review must retain authority;
- what would need to be tested in a real Stage 2 implementation.

## What This Is Not

- Not a certified process.
- Not a finished product.
- Not a safety claim.
- Not a proof that LLMs can verify code reliably.
- Not a claim that LLMs can certify safety-critical software.
- Not a fixed schema that future implementations should copy.
- Not a replacement for qualified human judgment.

## Core Distinctions

**Verification vs. validation**: verification asks whether the system was built
according to the specified requirements. Validation asks whether those
requirements describe the right system for the real world.

**Development signal vs. authority**: LLM review can be useful during
development. Authority-bearing review in high-consequence settings remains a
human and process responsibility.

**Evidence completeness vs. safety**: a readiness metric can show whether the
evidence surface is complete, current, and reviewed. It cannot prove the system
is safe.

**Deterministic assembly vs. model output**: a graph traversal can produce the
same review package every time. The model response to that package is still a
fallible developmental signal unless a human process promotes it.

## The Practical Test

If a proposed implementation cannot answer these questions, it is not yet a
Verification Compiler in the sense used here:

- What requirement is being checked?
- Which artifact version is being checked?
- What evidence was included?
- Who or what reviewed it?
- What result was produced?
- Can the same review package be reproduced later?
- What changed when evidence became stale?

