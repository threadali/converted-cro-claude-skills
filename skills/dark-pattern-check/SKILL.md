---
name: dark-pattern-check
description: Check a page, checkout, pricing display, popup, free trial or cancel flow for tricks that pressure or mislead people, such as fake countdown timers, false low stock, hidden fees, pre ticked extras, shaming decline buttons, filtered reviews and hard cancellation, and give the honest version of each that still converts. Use when asked whether something is a dark pattern or manipulative design, whether urgency or scarcity is allowed, how to add urgency honestly, to review a checkout, cookie banner, free trial or cancel flow for fairness, about fake reviews or crossed out prices, or before shipping any test that adds pressure. Not legal advice.
metadata:
  version: 1.0.0
---

# Dark pattern check

Some changes raise conversions by tricking people. They bring refunds, complaints, lost trust and, in many countries, fines. This skill finds those patterns and gives an honest version of each, because the honest version nearly always keeps most of the gain and all of the customer.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

This is not legal advice. It names the kind of rule that applies and where to look. Laws differ by country and change often, so regulated patterns go to a lawyer before launch.

## Before you start (restate in three lines)
1. The flow to check and the countries the visitors are in.
2. What the business sells and how it bills (one off, subscription, trial).
3. Which claims on the page depend on live data. Stock, deadlines, viewer counts, prices before a sale.

## The method
1. **Walk the flow as a customer**, including saying no, leaving and cancelling.
2. **Apply the one test** to every urgency, scarcity and saving claim. Is it true for every visitor at this moment? If reloading the page, opening a private window or coming back tomorrow changes the "fact", it is fake.
3. **Compare the two directions.** Is leaving as easy as joining, and is no as easy to choose as yes?
4. **Check each pattern** in the table.
5. **Write the honest version** for each finding, in real words.
6. **Mark the findings that touch a law** for legal review and say which kind of rule.

## Patterns and their honest versions
| Pattern | Why it is a problem | Honest version |
|---|---|---|
| A countdown that restarts on reload or never ends | A false limited time claim | A real end time, the same for everyone, shown with the date. The offer ends when it says |
| "Only 2 left" or "12 people are looking" from made up numbers | A false scarcity claim | Live stock shown only below a real level. Real counts or nothing |
| A crossed out price that was never charged | A false saving | A previous price that was really charged. In the European Union the reference is the lowest price of the 30 days before the sale |
| Fees that first appear at the last step | Drip pricing | The total with every unavoidable fee from the first time a price is shown |
| Paid extras, insurance or donations ticked in advance | Sneaking things into the basket | Unticked by default |
| Marketing consent ticked in advance | Not valid consent under European privacy law | Unticked, in plain words, separate from the terms |
| "No thanks, I do not like saving money" | Shaming the visitor into yes | "No thanks" |
| A decline or close control that is tiny, grey or hidden | Blocking the no | A visible control the same size as on any other dialog |
| A cookie banner with a big Accept and no Reject on the first screen | Steering consent | Accept and Reject on the same screen with the same weight |
| A free trial that turns paid without clear notice | A hidden subscription | The charge date and amount beside the sign up button, and a reminder before the charge |
| "8 a month" that is billed as 96 once a year | A hidden commitment | The billed amount and renewal date beside the monthly figure |
| Sign up online, cancel by phone | Obstruction | Cancel the same way and with the same effort as joining |
| Reviews that are invented, bought, filtered or written by staff | Fake social proof | Every real review, incentives disclosed, low ratings left in place |
| Ads or paid placements dressed as neutral results | Disguised advertising | A clear label |
| Asking again and again after a no | Nagging | Remember the answer for a sensible time |
| Questions with double negatives or confusing ticks | Trick wording | One plain positive statement per box |
| A chat assistant that passes for a person | Deception | Say it is automated at the start and answer honestly when asked |

## Where the rules come from
Give these as pointers, with the date you checked, and never as a legal opinion.
- European Union. Rules on unfair commercial practices cover false urgency and scarcity. Price rules set the 30 day reference price for announced reductions. Privacy law covers consent and cookie choices.
- United Kingdom. The Digital Markets, Competition and Consumers Act 2024 covers fake urgency, hidden fees and fake reviews, with large fines.
- United States. The Federal Trade Commission acts against deceptive design under the FTC Act, has a rule against fake reviews and testimonials, and online subscription law requires clear terms, consent and a simple way to cancel. Several states add their own renewal laws.

## Rules that matter
- Real urgency is fine. A sale that truly ends, stock that is truly low and a price that truly rises are facts worth stating clearly.
- When a person asks for a pattern that crosses the line, say the risk once in plain words (trust, refunds, the kind of rule involved), offer the honest version, and leave the decision to them.
- Never write a fake review, a fake count or a fake deadline.
- A test that wins by pressure must be read with refunds, cancellations and complaints as guardrails. `ab-test-design` sets them.
- Say the date of any legal fact you state and that it may have changed.

## Output format
1. Verdict in three sentences. How many findings and the most serious.
2. The findings table. Step, pattern, what was seen, why it matters, honest version, legal review needed or not.
3. Rewritten wording for each finding.
4. A list for the lawyer, with the countries involved.
5. What to measure after the change. Conversion next to refunds, cancellations and complaints.

## Related skills
`checkout-optimization`, `pricing-page-optimization`, `popup-optimization`, `trust-signals`, `signup-flow-optimization`.

## Limits
Say which steps you walked, that live data behind stock and timers was not inspected unless shown, which countries you assumed, the date of the legal pointers, and that this is not legal advice.
