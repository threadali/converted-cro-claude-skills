---
name: conversion-research
description: Find out why visitors do not convert before changing anything, using funnel counts, segment comparisons, heatmaps, session recordings, on page polls, customer interviews, review mining and support or sales questions, and return a ranked list of problems with the evidence and the visitor's own words. Use when asked for conversion research, why people leave or abandon, where the funnel leaks, a funnel analysis or drop off analysis, how to read heatmaps or session recordings, what to ask in an exit survey or customer interview, voice of customer research, or what to test next when the ideas have run out.
metadata:
  version: 1.0.0
---

# Conversion research

Most failed tests start from a guess. This skill replaces the guess with evidence. It uses numbers to find where people leave, then watching and asking to find why, and ends with a ranked problem list that feeds the test plan.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The conversion and the steps that lead to it.
2. Data you can reach. Analytics, recordings, heatmaps, survey tool, reviews, support inbox, sales notes. Mark each one available or not.
3. Traffic and conversions a month, so the plan fits the volume.
4. How long the person has. One afternoon, one week or one month changes which methods fit.

## The method
1. **Count the funnel.** List every step with the number of people who reached it in the same period. Work out the loss at each step in people, not only in percent. The largest loss in people comes first.
2. **Split it.** Compare phone with desktop, new with returning, and each traffic source. A large gap between two groups points at a cause. A page that converts at a third of the desktop rate on phones has a phone problem, not a copy problem.
3. **Watch.** Open 20 to 30 recordings of people who reached the leaking step and left. Tally what they do. Clicking things that are not links, scrolling up and down, stopping at one field, opening and closing the same section.
4. **Ask.** Put one question to visitors at the leaking step, and one to people who just converted. Talk to five recent customers.
5. **Mine what already exists.** Read reviews of the business and of its rivals, support tickets, chat logs and sales call notes. Copy the exact phrases people use for what they wanted, what worried them and what almost stopped them.
6. **Build the problem list.** One row per problem, with every piece of evidence that supports it. A problem seen in two or more sources ranks above one seen once.

## Which method answers what
| Method | Answers | Useful from |
|---|---|---|
| Funnel counts | Where people leave | Any traffic |
| Segment comparison | Who has the problem | About 100 conversions per group |
| Recordings | What they did before leaving | 20 to 30 sessions at the leaking step |
| Click and scroll maps | What gets attention and what is never seen | A few thousand views of the page |
| On page poll | What stopped them, in their words | 50 answers |
| Post purchase survey | What nearly stopped the ones who bought | 30 answers |
| Customer interviews | The whole story from first need to purchase | 5 people per customer type |
| Review and ticket mining | Doubts, wishes and the words people use | 50 reviews or tickets |
| Task based user test | Where a stranger gets stuck | 5 people per round |

## Questions that work
- At the leaking step. "What is stopping you from going ahead today?"
- On a pricing page. "What is missing or unclear on this page?"
- After purchase. "What nearly stopped you from buying?"
- After purchase. "What else did you consider, and why did you pick us?"
- In an interview. "Tell me about the day you started looking for this."
- To someone who cancelled or declined. "What would have had to be true for you to say yes?"

## Rules that matter
- What people do outranks what people say. When a recording and a survey disagree, trust the recording and ask again.
- Never ask a leading question, a yes or no question about the future, or "would you use" anything. Ask about what happened.
- Keep the visitor's exact words. They become headlines and objection answers later.
- Recordings and surveys must respect privacy. Mask personal fields, ask for consent where the law needs it, and never copy personal data into the report.
- Do not read a click map of 200 visits as if it were a fact. Say how many sessions each observation rests on.
- Research ends with a problem list, not with solutions. Solutions are written as hypotheses in `experiment-roadmap`.

## Output format
1. The funnel table with counts, loss per step and the split by device and source.
2. The problem list. Problem, step, who is affected, evidence from each source with counts, rank.
3. The word bank. Outcomes wanted, doubts and deal breakers, in the visitor's own words.
4. Three to five hypotheses in the form "because we saw this, we believe this change will do that".
5. What could not be learned and what to collect next.

## Related skills
`cro-audit` (review the page itself), `experiment-roadmap` (rank the hypotheses), `value-proposition` (use the word bank), `ab-test-design`.

## Limits
Say which data sources were available, the period covered, how many sessions, answers and interviews each finding rests on, and which findings are a single observation.
