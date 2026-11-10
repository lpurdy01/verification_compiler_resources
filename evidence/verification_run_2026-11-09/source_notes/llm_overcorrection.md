# LLM Systematic Overcorrection in Requirement Conformance Judgement (arXiv:2603.00539)

## Provenance

raw_url: https://arxiv.org/abs/2603.00539
summary_method: llm-from-url
method_note: quoted from the arXiv full text; Table 2 read 9 Nov 2026
summary_verified: true
revision: 2026-11-09. Useful Claims rewritten from Table 2. The paper's labels: FNR = correct code rejected (over-correction), FPR = buggy code accepted. The earlier note's "FPR >> FNR" used the opposite labels.

## Source

H. Jin and H. Chen, "Are LLMs Reliable Code Reviewers? Systematic Overcorrection in Requirement Conformance Judgement," arXiv:2603.00539, 2026.

## Useful Claims

- Abstract: "we uncover a systematic failure of LLMs in matching code to natural language requirements ... LLMs frequently misclassify correct code implementation as non-compliant or defective ... more detailed prompt design, particularly with those requiring explanations and proposed corrections, leads to higher misjudgment rates".
- Table 2 caption: "FNR reflects over-correction (rejecting correct implementations), while FPR reflects unsafe acceptance (accepting buggy implementations)."
- Table 2, Direct prompt (yes/no only), FPR vs FNR in %: GPT-4o HumanEval 2.44 vs 26.2, MBPP 3.70 vs 35.9, QuixBugs 10.9 vs 35.0; Claude-4.5-Sonnet HumanEval 2.44 vs 26.2, MBPP 6.57 vs 58.5; Llama-3.1-8B MBPP 3.56 vs 74.7; Mistral-Small QuixBugs 40.0 vs 40.0 (a tie). FNR exceeds FPR in 14 of the 15 model-benchmark cells under Direct.
- Full prompt (explanation and proposed fix): GPT-4o FNR rises to 73.2 (HumanEval) and 87.9 (MBPP); FNR is higher under Full than Direct in all 15 cells.
- Across all three prompts, FNR exceeds FPR in 42 of the 45 cells (two ties; one exception, Mistral-Small on QuixBugs under Direct+Explain, FPR 40.0 vs FNR 32.5). So models reject correct code more often than they accept buggy code, and more so when asked to explain and propose a fix.

## Why It Matters

Empirical basis for keeping a model's PPV and NPV separate rather than one accuracy number: in this study the dominant error is rejecting correct code (the paper's FNR), and fuller prompts that ask for an explanation and a fix raise it.
