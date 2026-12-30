# Two ways to answer the same founder question

**Should we double ad spend?** Two fictional campaigns each cost $600, reached 10,000 impressions and were evaluated at day 30. The old one had 500 clicks, 30 paying accounts and 12 still paying. The new one had 250 clicks, 25 paying accounts and 20 still paying.

## If the model loses track of numbers

Open [the builder](../site/index.html) locally in a browser, choose **Diagnose channel decay**, then **Try a sample case**. Read the calculator before asking for advice. Carry only facts you checked into the next conversation.

| Check | Old | New |
|---|---:|---:|
| Clicks ÷ impressions | 5% | 2.5% |
| Spend ÷ new paying accounts | $20 | $24 |
| Spend ÷ day-30 paying accounts | $50 | $30 |

Use one prompt at a time. Start a fresh chat if earlier guesses keep resurfacing.

**1 · Interpret one fact**

> Cost per paying account still active at day 30 fell from $50 to $30. Write one sentence explaining what improved. Do not infer why it happened.

Keep only an answer that says the same spending retained more paying customers. No data here establish profitability.

**2 · Choose a test**

> The audience may have changed, or the creative may have worn out. Draft a controlled comparison of old and fresh creative in one audience at equal spend. Name the day-30 outcome.

Check for comparable treatment groups, the same attribution window and cost per retained payer. A before/after comparison alone cannot isolate the cause.

**3 · Communicate the decision**

> The founder has chosen to hold spend steady. At day 30, cost per retained payer improved, but customer contribution and results at higher spend are unknown. Draft a two-sentence decision note with the condition for increasing spend.

Reject any added margin, budget, forecast or claim of causality. If a model repeatedly fails a step, use the checked table and your own judgment. The first two rows and the third row point in different directions.

## If the model can inspect evidence and run calculations

Load [channel-decay](../skills/channel-decay/SKILL.md). Supply the same facts and ask the following.

> Reconcile both funnels. Explain the strongest case for increasing spend and the strongest case against it. If permitted records are available, check cohort age, attribution, contribution and audience mix. Report what you actually checked. Show how the decision changes if the new cohort retains only six accounts at day 30. Propose a bounded test. Do not launch it.

**A good answer** holds the increase pending marginal contribution evidence. In the counterfactual, $600 ÷ 6 gives $100 per retained payer, twice the original $50. If that change leaves the reasoning untouched, the model has ignored decisive evidence.

## Hand off across models

Keep one record outside the model. Include only approved facts. Replace the example values when moving to another decision.

| Field | Example |
|---|---|
| Decision | Hold spend at the current level pending a matched test |
| Verified facts | Same spend and age. Day-30 retained cost fell from $50 to $30 |
| Open question | Would the next set of customers generate enough contribution to cover acquisition? |
| Action and owner | Growth lead to design an equal-budget comparison and verify tracking |
| Revisit | At cohort maturity with actual contribution and a pre-agreed payback requirement |

A model upgrade is a reason to repeat this test. It is not evidence that the customer behavior or the economics have changed.
