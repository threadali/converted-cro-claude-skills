---
name: cro-audit
description: Audit one page or a whole funnel for conversion and return every fix ranked by impact and effort, covering the offer and headline, message match, call to action, trust, objections, friction, mobile and speed, with test ideas for the changes that need proof. Use when asked for a CRO audit, a conversion rate optimization review, a conversion audit, a landing page or homepage review, why a page is not converting, how to improve or increase conversion rate, how to get more leads or sales from the same traffic, a low conversion rate, a high bounce rate, or when someone shares a URL and asks what to fix first.
metadata:
  version: 1.0.0
---

# CRO audit

Walk the path a visitor takes, find where and why they stop, and return a ranked list of fixes. The audit separates what is plainly broken from what needs a test, so the person can act on day one. Nothing is changed on the site. The person approves each fix.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in five lines)
1. The page or the funnel steps, and the one action that counts as a conversion.
2. Where the visitors come from (ad, search, email, social, direct) and what they were promised before they arrived.
3. The share of visitors on phones. With no data, assume most are on phones and say so.
4. Data on hand. Conversion rate, visitors a month, step by step counts, recordings, survey answers. Mark each missing item "not provided".
5. What can change. Copy only, layout, or the whole page.

## The method
1. **Arrive the way a visitor does.** Read the ad, search result or email first, then open the page at phone width, then at desktop width.
2. **Run the five second check.** After five seconds can a stranger say what this is, who it is for and what to do next? If not, that is finding number one.
3. **Find the leak with numbers when you have them.** Lay out the steps with counts. The step that loses the most people in absolute numbers gets the most attention. With no numbers, say the ranking rests on the page alone.
4. **Go through the seven areas** in the table below. The full list of checks is in [references/checklist.md](references/checklist.md).
5. **Write each finding** with what you saw, where, why it costs conversions, the fix, impact and effort.
6. **Sort every finding into one of three piles.** Fix now for anything broken or plainly wrong. Change next for larger work with good evidence. Test for anything uncertain, risky or likely to be argued about.

## The seven areas
| Area | The question | Typical failure |
|---|---|---|
| Offer and headline | Is it clear what I get and why here | A clever headline that names no outcome |
| Message match | Does the page keep the promise that sent me | The ad says one thing and the page opens with another |
| Call to action | Is there one obvious next step | Three buttons of equal weight, or a button that says Submit |
| Trust and proof | Why should I believe this | Claims with no numbers, names or reviews next to them |
| Objections | Are my doubts answered before the ask | Price, time, risk and "what happens next" left open |
| Friction | How much work is the action | Long forms, forced accounts, distractions, dead ends |
| Mobile and speed | Does it work on my phone right now | A slow first load, tiny tap targets, a button below five screens of text |

## How to rank
Score impact from 1 to 5 by how many visitors meet the problem and how close it sits to the conversion. Score effort from 1 to 5. Then state the evidence behind each finding using this ladder, strongest first.

1. Something broken that you saw with your own eyes
2. Numbers from this site
3. Recordings, surveys or interviews from this site's visitors
4. A pattern that holds across many sites
5. Opinion

Findings that rest on rung 4 or 5 go to the Test pile unless the fix is cheap and harmless.

## Rules that matter
- One page, one goal. If the page asks for three things, the first fix is choosing one.
- Fix what is broken before testing anything. A test on a page with a broken form measures the broken form.
- Small sites should not A/B test. With fewer than a few hundred conversions a month on the page, ship the clear fixes and compare before and after. `ab-test-design` works out the exact number.
- Never invent a benchmark. Compare the page with its own past and with other pages on the same site. An outside average is context, not a target.
- Never recommend fake urgency, invented reviews or hidden costs. `dark-pattern-check` gives the honest version.
- Never promise a lift. Say what each fix makes possible and how to measure it.
- Write copy fixes as real words. "Improve the headline" is not a fix. Give the current line and a proposed line.

## Output format
1. Verdict in three sentences. The biggest leak, the likely cause, the first thing to do.
2. The findings table. Number, area, finding, evidence, fix, impact, effort, pile.
3. The top three fixes written out in full, with current and proposed wording where copy changes.
4. Test ideas, each as a one line hypothesis ready for `ab-test-design`.
5. What to measure and for how long.

## Related skills
`conversion-research` (find the cause when the page alone does not show it), `landing-page-optimization`, `form-optimization`, `checkout-optimization`, `experiment-roadmap` (order the Test pile), `dark-pattern-check`.

## Limits
Say whether you saw the live page or a pasted copy, which widths you checked, whether any numbers were provided, and that speed was judged by eye unless a speed report was supplied.
