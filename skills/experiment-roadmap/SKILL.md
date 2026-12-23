---
name: experiment-roadmap
description: Turn a pile of ideas and audit findings into a ranked testing plan, with each idea scored on evidence, reach, impact and ease, sorted into fix now, test or research more, sized against the real traffic and laid out as a quarter of experiments with a results log. Use when asked what to test first, to prioritise A/B test ideas or CRO ideas, to build a CRO roadmap, an experimentation roadmap, a testing backlog or an optimisation plan, to score ideas with ICE or PIE, how many tests the traffic allows, or how to set up a CRO process or program.
metadata:
  version: 1.0.0
---

# Experiment roadmap

Ideas are cheap and traffic is not. A site can only run so many honest tests in a quarter, so the order matters more than the list. This skill scores each idea on what is known, checks it against the traffic available and returns a plan the team can follow week by week.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The goal for the period and the metric it is counted in.
2. The ideas and findings to rank, and where each came from.
3. Traffic and conversions a month for each page or step involved.
4. Who builds, who designs and how many changes they can ship a month.

## The method
1. **Write every idea in one shape.** The problem, the evidence, the proposed change, the page and the metric. An idea with no problem behind it goes to the research pile.
2. **Sort into three piles.** Fix now for broken things and plain mistakes, which need no test. Test for changes whose effect is uncertain or that carry risk. Research more for ideas with no evidence yet.
3. **Score the test pile** with the table below.
4. **Check each test against traffic.** Use `ab-test-design` to get the run time. A test that would take longer than about eight weeks moves to "ship and compare" or waits for a bolder version.
5. **Lay out the quarter.** One test at a time per page and per metric. Fixes ship alongside. Leave a week between tests on the same page.
6. **Set up the log** so every result is kept, including losses.
7. **Set the review rhythm.** A short check each week, a rescore each month as results arrive.

## Scoring
Score each from 1 to 5 and write the reason beside the number.

| Score | 1 means | 5 means |
|---|---|---|
| Evidence | An opinion | Seen in this site's numbers and in what visitors said |
| Reach | Few visitors meet it | Most visitors on a main path meet it |
| Impact | A small detail far from the conversion | Changes the offer or removes a blocker at the conversion step |
| Ease | Weeks of design and build | A copy change in an afternoon |

Add the four scores. Break ties by evidence. Evidence counts on purpose, because the idea the loudest person likes should not jump the queue.

## How many tests the traffic allows
Work it out before promising a number. Take the visitors a month on the page, divide by the total sample the test needs, and that is roughly how many tests that page can carry in a month. Most small and mid sized sites can run one or two honest tests a month on their busiest step, and none on the quiet ones. The quiet ones get fixes and before and after comparisons.

## The log
One row per experiment. Date, page, hypothesis, primary metric, sample size, result with interval, decision, what was learned, link to the variant. Read the log before adding an idea, so nothing already tried is tried again by accident.

## Rules that matter
- Fixes never wait behind tests. A broken form is fixed today.
- Do not test what you would ship anyway whatever the result.
- Do not run two tests on the same visitors and the same metric at once.
- Rank by the scores, then let the person change the order. The roadmap is a proposal until confirmed.
- A plan with ten tests for a site that can carry three is not a plan. Cut it and say what was cut.
- Keep at least one bold test in each quarter. Small safe tweaks rarely move a rate enough to detect.
- Never promise a total lift for the quarter.

## Output format
1. The three piles with counts.
2. The fix list, in order, with owner and effort.
3. The scored test table. Idea, page, evidence, reach, impact, ease, total, run time.
4. The quarter plan by week, with one line per test and the fixes that ship beside it.
5. The research list with the cheapest way to get evidence for each idea.
6. The empty log with its columns, ready to fill.

## Related skills
`cro-audit` and `conversion-research` (where ideas come from), `ab-test-design`, `ab-test-analysis`.

## Limits
Say which traffic numbers were supplied and which were assumed, that scores are judgments with reasons and not measurements, and that run times assume the baseline rates given.
