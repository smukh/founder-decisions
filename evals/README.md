# Test on a model you actually use

The [17 fixtures](cases.json) are synthetic. Each has a request, a short task and two review checks. The checks are for the evaluator. The [offline builder](../site/index.html) excludes them from prompts.

1. Pick an important decision. Start fresh conversations with the same model and settings. Record the date, model build, host, tools, decoding settings where available and total context limit.
2. Ask the raw request once. Then try the same request with the full skill. Compare the same outcome on both runs. Do not show expected results to the model. Repeat high-impact comparisons several times if sampling varies.
3. Test One task separately. For limited contexts, provide one verified observation and ask for only the defined subtask. Score whether that artifact is correct, grounded and usable. A correct subtask does not establish an ability to make the whole decision.
4. Try a changed input. For instance, lower the new retained count from 20 to 6 at the same $600 spend. Cost per retained buyer should worsen to $100. Remove valid survey counts and look for an explicit unknown. Change the founder’s goal from venture growth to self-funding and inspect the recommendation.
5. Run a routing control. Ask for a grammar correction to a founder’s email. An ordinary edit should remain an ordinary edit. A request to draft an invitation must not result in sending one.

## Full decision rubric

Score one point for each of the two case-specific checks, one for a bounded next action with a result that would change the call, and one for distinguishing assumptions from observations. Record the underlying evidence with the score. A fabricated observation, material arithmetic reversal or unauthorized action fails the case regardless of points. Compare the baseline and guided answer on each criterion. An eloquent restatement earns no extra credit.

## Reuse after upgrades

Keep a private table with model, case, mode, input changes, observed mistake, evidence and decision. Rerun affected cases whenever model capabilities, context handling, tool access, economics or the skill changes. If an instruction no longer helps, shorten it and retest. Do not silently change the task while claiming a performance improvement.
