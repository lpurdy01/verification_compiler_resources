# Anthropic (2024) — Model Card Addendum: Claude 3.5 Haiku and Upgraded Claude 3.5 Sonnet

## Provenance

raw_url: https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf
summary_method: llm-from-url
method_note: figures read from the PDF, 5 and 9 Nov 2026
summary_verified: true
note: vendor self-reported results, Claude models only. An alternative not from Anthropic is the DeepSeek-V3 report (arXiv:2412.19437, Table 6: HumanEval-Mul against SWE-bench Verified, gaps about 31–55 points).

## Useful Claims

- Table 2 (SWE-bench Verified, % of problems whose final solution passed all tests): Claude 3.5 Sonnet (New) 49.0%, Claude 3.5 Haiku 40.6%, Claude 3.5 Sonnet 33.4%, Claude 3 Opus 22.2%, Claude 3 Haiku 7.2%.
- Table 7 (HumanEval, 0-shot, Python coding tasks): Claude 3.5 Sonnet (New) 93.7%, Claude 3.5 Sonnet 92.0%, Claude 3 Opus 84.9%.
- Table 8 (HumanEval, 0-shot): Claude 3.5 Haiku 88.1%, Claude 3 Haiku 75.9%.
- Same-model gaps, HumanEval minus SWE-bench Verified: 3.5 Sonnet (New) 44.7 points, 3.5 Haiku 47.5, 3.5 Sonnet 58.6, 3 Opus 62.7, 3 Haiku 68.7. So 45–69 percentage points for the same model between two "code tasks".

## Why It Matters

A primary source reporting both benchmarks for the same models from one evaluator: "good at code" on one benchmark does not predict the other.
