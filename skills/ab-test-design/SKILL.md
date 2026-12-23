---
name: ab-test-design
description: Design an A/B test that can give a trustworthy answer, with a written hypothesis, one primary metric, guardrail metrics, the sample size and run time worked out before launch, a brief for the variant and a launch checklist. Use when asked to plan, set up or run an A/B test, a split test or an experiment, write a test hypothesis, work out sample size or how long to run a test, decide whether there is enough traffic to test, choose between A/B and multivariate testing, or test a landing page, headline, button, price display or checkout change. Use it before any test is launched, even when the plan looks simple, because it runs the sample size calculator script.
metadata:
  version: 1.0.0
---

# A/B test design

A test is only worth running if it can tell a real change from noise. That is decided before launch, by the hypothesis, the metric and the sample size. This skill writes the plan and says plainly when the traffic is too low to test at all.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in five lines)
1. The change to test and the evidence that suggested it.
2. The page or step, and the visitors a day who would enter the test.
3. The current conversion rate on the metric that matters, over the last four weeks or more.
4. The smallest improvement that would be worth shipping.
5. The testing tool and who builds the variant. With no tool named, write the plan tool free.

## The method
1. **Write the hypothesis.** "Because we saw (evidence), we believe (change) for (audience) will (effect). We will know when (metric) moves by (amount)." No evidence means the idea goes back to `conversion-research`.
2. **Choose one primary metric.** The one closest to money that the test can move. Orders, qualified leads, paid sign ups. Clicks on a button are rarely it.
3. **Choose guardrail metrics.** Things that must not get worse. Revenue per visitor, refund or cancel rate, lead quality, page speed, errors.
4. **Work out the sample size** with the script below, or the table when no shell is available.
5. **Set the run time.** Whole weeks, at least two, so every weekday is covered evenly. Write the end date into the plan.
6. **Brief the variant.** What changes, what must stay the same, how it looks on a phone. One idea per test, even when that idea touches several elements.
7. **Run the launch checklist.**
8. **Write the decision rule now.** What result means ship, drop or run again. `ab-test-analysis` applies it.

## Sample size
Run the calculator from this skill's folder.

```
python scripts/sample_size.py --baseline 0.03 --mde 0.20 --daily-visitors 1500
```

Use `python3` where `python` is not found. `--baseline` is the current conversion rate as a fraction. `--mde` is the smallest relative lift worth detecting. `--daily-visitors` is everyone entering the test per day. Add `--variants 3` when two versions face one control.

Visitors needed in each variant at 95 percent confidence and 80 percent power.

| Current rate | Lift of 10% | Lift of 20% | Lift of 30% | Lift of 50% |
|---|---|---|---|---|
| 1% | 163,095 | 42,693 | 19,827 | 7,750 |
| 2% | 80,682 | 21,109 | 9,798 | 3,826 |
| 3% | 53,211 | 13,914 | 6,455 | 2,518 |
| 5% | 31,234 | 8,158 | 3,780 | 1,471 |
| 10% | 14,751 | 3,841 | 1,774 | 686 |

Lifts are relative. A lift of 20 percent on a rate of 3 percent means 3.6 percent.

## When the traffic is too low
If the run time comes out above about eight weeks, do not run the test. Choose one of these and say which.
- Test a bolder change that could move the rate by 30 to 50 percent.
- Test on a page or step with more traffic.
- Ship the change when it is a clear fix, and compare the four weeks before with the four weeks after, noting anything else that changed.
- Run a five person user test on both versions to catch the obvious loser.

## Launch checklist
- Both versions checked on the main phones and browsers, with the conversion firing in each
- Visitors are split by person, not by visit, and stay in the same version when they return
- The split is the planned one (50 and 50 unless stated)
- Traffic sources and campaigns are the same for both versions
- The variant does not flash the original before loading
- No other test or launch touches the same page or metric in the period
- Sales, holidays and campaigns in the period are written into the plan
- The end date and the decision rule are written down and shared

## Rules that matter
- Never stop a test early because it looks like a winner. Checking daily and stopping at the first good number turns noise into "wins".
- Never change the variant, the split or the metric after launch. That is a new test.
- One primary metric. Reading ten metrics and picking the one that moved is not a result.
- A/B tests compare whole versions. Testing several elements in every combination needs many times the traffic and is rarely worth it.
- For pages that rank in search, serve the variant on the same URL or point a canonical link at the original, use temporary redirects, and remove the test code when done.
- Price tests need care. Showing different prices to different people for the same thing can break trust and, in some places, rules. Test how the price is presented, or get advice first.
- The plan is a suggestion until the person confirms it. Nothing is launched for them.

## Output format
1. Go or no go on testing, with the reason in two sentences.
2. The hypothesis.
3. The metric table. Primary, guardrails, how each is counted.
4. Sample size, daily traffic, run time and end date, with the calculator output.
5. The variant brief.
6. The launch checklist filled in as far as known.
7. The decision rule.

## Related skills
`ab-test-analysis` (read the result), `experiment-roadmap` (what to test first), `conversion-research` (where hypotheses come from), `cro-audit`.

## Limits
Say where the baseline rate and traffic numbers came from, that the size assumes a simple two sided test on a conversion rate, and that revenue metrics need a different calculation with more traffic.
