---
name: ab-test-analysis
description: Read A/B test results and decide ship, drop or run again, with a sample ratio check, the lift with its confidence interval, statistical significance, guardrail metrics, cautions on segments and a plain write up of what was learned. Use when asked to analyse or interpret an A/B test or split test, whether a result is statistically significant, how to calculate significance or a p value, whether a test can be stopped early, what an inconclusive test means, why a winning test did not raise revenue, sample ratio mismatch, or how to write up an experiment. Use it whenever test numbers are shared, even when the sums look easy to do by hand, because it runs the validity checks and the significance calculator script.
metadata:
  version: 1.0.0
---

# A/B test analysis

A test result is a range, not a single number, and it only counts if the test itself was sound. This skill checks the test first, reads the result second, and ends with a decision and a record the next person can learn from.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The hypothesis, the primary metric and the guardrails as written before launch. With no written plan, say that the reading is weaker for it.
2. Visitors and conversions for each version, the planned split and the planned sample size.
3. Start and end dates and whether the test ran its full planned time.
4. Anything unusual in the period. A sale, an outage, a campaign, a change to the variant.

## The method
1. **Check the test before the result.** Did it reach the planned sample and run whole weeks? Was anything changed after launch?
2. **Check the split.** Compare the visitors in each version with the planned split. The script does this. A split that is off by more than chance means the test is broken, and no result from it can be trusted.
3. **Read the primary metric** with the script. Note the rate for each version, the relative lift, the interval and the p value.
4. **Read the guardrails.** A win on the primary metric with revenue per visitor or lead quality down is not a win.
5. **Apply the decision table.**
6. **Look at segments last, and only for ideas.** Phone and desktop, new and returning. A segment "win" found after the fact is a hypothesis for the next test.
7. **Write it up** and add it to the log.

## The calculator
Run it from this skill's folder.

```
python scripts/ab_significance.py --visitors-a 10480 --conversions-a 314 --visitors-b 10391 --conversions-b 372
```

Use `python3` where `python` is not found. It prints the rate for each version, the relative lift, the difference with a 95 percent interval, the p value and the sample ratio check. Add `--split 0.6` when the control was meant to get 60 percent of the traffic.

## Decision table
| What you see | Decision |
|---|---|
| The split check fails | The test is invalid. Find the cause, fix it, run again |
| Planned sample reached, B ahead, interval clear of zero, guardrails held | Ship B. Watch the metric for four weeks after |
| Planned sample reached, B behind, interval clear of zero | Keep A. Record why the idea failed |
| Planned sample reached, interval narrow and around zero | No real difference. Choose on cost, speed or preference |
| Interval wide and crossing zero | The test was too small to tell. Run a larger or bolder test, or drop the idea |
| B ahead on the primary metric, a guardrail worse | Do not ship. Work out what the variant damaged |
| Stopped before the planned sample | Treat as unfinished, whatever the number says |

## Plain words for the numbers
- **Interval.** The range the true difference most likely sits in. Plan around the low end, not the middle.
- **p value.** How often a gap this large would show up if the two versions were really the same. It is not the chance that B is better.
- **Significant.** The p value is under the limit set before the test, usually 0.05. It says the gap is unlikely to be noise. It does not say the gap is large or worth the cost.
- **Sample ratio check.** Whether the traffic was split as planned. A failed check usually means a bug in assignment, tracking, redirects or bot filtering.

## Rules that matter
- A result that looks too good is usually a bug. Check tracking before celebrating a lift above 30 percent.
- Do not add up the lifts of past winners to forecast revenue. Measured lifts shrink after launch, and the low end of the interval is the honest figure.
- Do not rescue a flat test by searching segments until one is significant. With enough segments one always is.
- The first days of a new design can run high or low because it is new. That is one more reason to run whole weeks.
- An inconclusive test is still a result. It says this change does not matter much, which saves building on it.
- Report losses and flat tests with the same care as wins.

## Output format
1. The decision in one sentence.
2. Validity checks. Sample reached, whole weeks, split check, changes during the test.
3. The result table. Version, visitors, conversions, rate, lift, interval, p value, with the calculator output.
4. Guardrails with their change.
5. What was learned about the visitor, in two sentences.
6. The next step. Ship, the follow up test, or drop.
7. The log entry. Date, hypothesis, result, decision, link to the variant.

## Related skills
`ab-test-design` (plan the test), `experiment-roadmap` (the log and the next test), `conversion-research`.

## Limits
Say whether a written plan existed, where the numbers came from, that the method is a two sided test on a conversion rate, and that revenue per visitor needs the raw order data to test properly.
