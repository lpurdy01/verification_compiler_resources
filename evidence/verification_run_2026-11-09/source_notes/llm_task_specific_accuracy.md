# LLM Task-Specific Accuracy — MMLU-Pro (Wang et al., 2024)

## Provenance

raw_url: https://arxiv.org/abs/2406.01574
summary_method: llm-from-url
method_note: quoted from the arXiv full text, read 5 and 9 Nov 2026
summary_verified: true
revision: 2026-11-09. The earlier version credited the paper to "TIGER-AI-Lab", read its 16–33% as variance across domains, and carried an unsourced "35–50 percentage point" HumanEval/SWE-bench gap from two blog posts. The gap now has its own source note (anthropic_model_card_oct2024).

## Source

Y. Wang et al. (17 authors), "MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark," NeurIPS 2024 Datasets and Benchmarks Track, arXiv:2406.01574.

## Useful Claims

- Abstract: experiments show that MMLU-Pro raises the challenge, "causing a significant drop in accuracy by 16% to 33% compared to MMLU but also demonstrates greater stability under varying prompts." The 16–33% is the drop when models move from MMLU to the harder MMLU-Pro; it is not a spread across subjects.
- Section 5.2: "Among the 14 subjects evaluated, Engineering and Law consistently scored lower."
- "models utilizing Chain of Thought (CoT) reasoning achieved better performance on MMLU-Pro compared to direct answering, which is in stark contrast to the findings on the original MMLU". The benefit of a prompting technique itself depends on the task.
- Together: one model's accuracy differs by benchmark and by subject, so one global accuracy figure does not describe it.

## Why It Matters

Supports per-task model accuracy profiles (REQ-4.3) rather than a single global accuracy rating.
