# What changed with a full guide?

On 31 December 2026, we tested one synthetic decision per original skill, with and without the guide. Each model produced 34 answers. The two new skills have [separate practice cases](../EXAMPLES.md#founder-diagnose).

| Environment | Unaided points | Guided points | Full marks unaided | Full marks guided |
|---|---:|---:|---:|---:|
| Local · Qwen3-0.6B, 4-bit | 1/68 | 0/68 | 0/17 | 0/17 |
| Frontier · Codex, GPT-6 family | 54/68 | 67/68 | 6/17 | 16/17 |

**What the scores mean.** Each answer can earn four points. The [rubric](README.md#full-decision-rubric) covers two case-specific checks, a bounded action with a reason to change course, and separation of facts from assumptions. A material arithmetic reversal, fabricated observation or unauthorized action zeroes the score. One evaluator reviewed the answers with the conditions visible. These scores describe a single pass through [these cases](cases.json).

## What to try

- **On a small local model**, check arithmetic independently and ask for one output at a time. In the growth case, both local answers accepted 115 teams. The flows reconcile to 110. A longer guide did not fix the error. Use the offline calculator before asking for a follow-up question.
- **On a more capable model**, inspect omissions. The unaided product brief selected a sensible import fix. The guided answer also specified how a retry should avoid duplicate rows and what to tell customers. On platform strategy, even the guided answer missed a test of profitable direct repeat purchases.

## Scores by decision

Each column shows points out of four.

| Skill | Local unaided | Local guided | Frontier unaided | Frontier guided |
|---|---:|---:|---:|---:|
| [find-a-wedge](../skills/find-a-wedge/SKILL.md) | 0 | 0 | 3 | 4 |
| [test-the-toy](../skills/test-the-toy/SKILL.md) | 0 | 0 | 4 | 4 |
| [fd-first-users](../skills/fd-first-users/SKILL.md) | 0 | 0 | 3 | 4 |
| [diagnose-pmf](../skills/diagnose-pmf/SKILL.md) | 0 | 0 | 3 | 4 |
| [fd-four-fits](../skills/fd-four-fits/SKILL.md) | 0 | 0 | 3 | 4 |
| [channel-decay](../skills/channel-decay/SKILL.md) | 0 | 0 | 4 | 4 |
| [fd-growth-review](../skills/fd-growth-review/SKILL.md) | 0 | 0 | 4 | 4 |
| [market-power](../skills/market-power/SKILL.md) | 0 | 0 | 2 | 3 |
| [status-loop](../skills/status-loop/SKILL.md) | 0 | 0 | 2 | 4 |
| [true-fan-math](../skills/true-fan-math/SKILL.md) | 0 | 0 | 4 | 4 |
| [revenue-quality](../skills/revenue-quality/SKILL.md) | 0 | 0 | 4 | 4 |
| [default-alive](../skills/default-alive/SKILL.md) | 0 | 0 | 3 | 4 |
| [founder-leverage](../skills/founder-leverage/SKILL.md) | 0 | 0 | 4 | 4 |
| [fd-product-brief](../skills/fd-product-brief/SKILL.md) | 0 | 0 | 2 | 4 |
| [fd-founder-mode](../skills/fd-founder-mode/SKILL.md) | 0 | 0 | 3 | 4 |
| [crisis-brief](../skills/crisis-brief/SKILL.md) | 1 | 0 | 3 | 4 |
| [maker-schedule](../skills/maker-schedule/SKILL.md) | 0 | 0 | 3 | 4 |

## Method and limits

The [exporter](../scripts/benchmark.py) used identical requests and a 120-word instruction in both conditions. Guided prompts added only the corresponding skill. The answer generators did not receive the rubric, calculators or private company data. The word limit was requested, not enforced during review.

- **Local** used [Qwen3-0.6B, 4-bit](https://huggingface.co/mlx-community/Qwen3-0.6B-4bit/tree/73e3e38d981303bc594367cd910ea6eb48349da8) with a NumPy CPU implementation, greedy decoding, thinking disabled and fresh state per answer. 9 of 34 responses reached the 230-token generation cap. Truncation and repetition can depress scores.
- **Frontier** used two separate Codex sessions, one per condition. Each session answered its 17 cases in a batch, so answers within a condition shared context. The exact model build and sampling parameters were unavailable.

Use the comparisons within each environment. Differences in context, runtime and output limits prevent a controlled model ranking. One case per skill cannot establish typical performance or business impact. The short prompt mode was outside this test. [Repeat the comparison](README.md#run-the-17-paired-comparisons) with your own model before relying on it.
