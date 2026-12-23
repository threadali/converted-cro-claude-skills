# A first CRO audit

One real request to the `cro-audit` skill, run through the installed plugin in Claude Code on 22 December 2026. The business and the page are made up, so the skill worked only from the description in the request. The reply is shown as it came back, with nothing edited. Your wording will differ from run to run.

## The request

> Audit this landing page for conversions. It is a made up example, so work only from what I describe and do not browse. It is for a plumbing company and gets 2,400 visitors a month from Google Ads, 78 percent on phones, with 31 quote requests a month. The ad says "Emergency plumber in 60 minutes". The page headline is "Welcome to Acme Plumbing". There is a top menu with 7 links, three buttons of the same size (Call, Get a quote, Read our blog), a 9 field quote form below four screens of text, no reviews on the page although they have 212 Google reviews at 4.8, and no price or call out fee anywhere. I can only change copy and layout. Should we A/B test a new headline? Keep it under 700 words.

## The reply

**Brief (as I read it):**
1. The page is a Google Ads landing page for Acme Plumbing. A conversion is a quote request. Phone calls probably count too, but you didn't give a call count.
2. Visitors arrive from an ad that promises "Emergency plumber in 60 minutes".
3. 78% of visitors are on phones.
4. Data: 2,400 visits and 31 quotes a month, so about 1.3%. Call counts, funnel steps, recordings and speed: not provided.
5. You can change copy and layout only.

I worked only from your description. I didn't see the page and checked no screen widths. Speed is not assessed.

## Verdict
The biggest leak is the first screen. Someone with a burst pipe was promised a plumber in 60 minutes and lands on "Welcome to Acme Plumbing" with three equal buttons. The page never tells that visitor how fast, how much, or whether Acme can be trusted. Fix the headline, make Call the only main button, and move proof and the form up. Do this before any testing.

## Findings
| # | Area | Finding | Evidence | Fix | Impact | Effort | Pile |
|---|---|---|---|---|---|---|---|
| 1 | Message match | The ad says "60 minutes" but the headline says "Welcome" | Described | Headline repeats the promise | 5 | 1 | Fix now |
| 2 | Call to action | Call, Quote and Blog buttons are the same size | Described | Call is the main button, Quote second, Blog removed | 5 | 1 | Fix now |
| 3 | Mobile | On phones (78%) the form sits below four screens of text | Described + your numbers | Sticky Call bar; short form near the top | 5 | 2 | Fix now |
| 4 | Trust | 212 reviews at 4.8 are not on the page | Described | Star rating near the headline, 3 real quotes near the form | 4 | 1 | Fix now |
| 5 | Objections | No price or call-out fee shown | Described | State the fee, or "Fixed price agreed before we start" | 4 | 1 | Fix now* |
| 6 | Friction | 9-field form | Described | Cut to 3: name, phone, problem | 4 | 2 | Fix now |
| 7 | Friction | 7-link menu on a paid page | Common pattern | Logo and phone number only | 3 | 1 | Fix now (cheap, harmless) |
| 8 | Copy | Four screens of text | Described | Cut to short sections: services, area, how it works, FAQ | 3 | 3 | Change next |

*Only publish a fee the business actually charges. The same goes for "60 minutes": if it isn't true for every postcode, the ad and the page both need to say where it applies.

## Top three fixes in full
**1. Headline (first screen)**
- Current: "Welcome to Acme Plumbing"
- Proposed: "Emergency plumber at your door in 60 minutes"
- Subline: "Local, 24/7. ★ 4.8 from 212 Google reviews. [Call-out fee, e.g. £X] — fixed price agreed before we start."

**2. One main action**
- On phones, use a sticky full-width "Call now – plumber in 60 min" button.
- Secondary text link: "Not urgent? Get a quote in 30 seconds."
- Remove the blog button from this page.

**3. Short form plus proof, high on the page**
- Fields: Name, Phone, "What's the problem?" (dropdown: leak, blocked drain, no hot water, other).
- Button: "Send – we'll call you back in 10 minutes". Only use this if it's true.
- Put three dated Google review quotes beside the form, plus a "See all 212 reviews" link.

## Should you A/B test a new headline?
No, not now. At 1.3% with 2,400 visits, detecting even a 30% lift would take roughly 26,000 visitors, which is about 11 months. Tests that run that long get skewed by seasonal changes and edits to the ads. There's a second reason too: the current page is plainly broken. A test would mostly measure the broken page, not which headline is better.

Ship fixes 1 to 7 together and compare before and after.

Later, if you get enough traffic, here are test ideas ready for `ab-test-design`:
- Showing the call-out fee raises calls plus quotes, because price worry blocks emergency buyers.
- A 2-step form (problem first, then contact details) raises completions over the 3-field version.

## What to measure and for how long
- **Main measure:** calls plus quote requests per visitor. Call tracking is essential: on a phone-heavy emergency page, most leads probably come from calls, and you aren't counting them now.
- **Lead quality checks:** cost per lead, and the share of leads that become booked jobs.
- **How long:** a 4-week baseline before the change and 4 to 6 weeks after it, with the ads and budget unchanged.
- **What a result looks like:** treat it as a guide, not proof. With about 31 quotes a month, a change under roughly 40% may just be noise.

## Open questions
1. **Is "60 minutes" true everywhere you serve?** This decides whether the headline can make the promise as written. My default is to add "in [area]".
2. **What is the real call-out fee, or do you price on site?** This decides whether fix 5 shows a number or "fixed price before we start". My default is the fixed-price wording.
3. **Are calls tracked?** This decides whether we can measure the result at all. My default is to set up call tracking before shipping.

I can also turn this into a shareable page for the client.

## A note on the sample size

The reply estimated the test size by reasoning, because the request did not allow it to run scripts. The calculator in `ab-test-design` gives the exact figure for the same numbers, and the answer stays the same.

```
$ python skills/ab-test-design/scripts/sample_size.py --baseline 0.0129 --mde 0.30 --daily-visitors 80
Baseline conversion rate   1.29%
Rate the test can detect   1.68% (relative change +30%)
Confidence and power       95% and 80%
Visitors per variant       15,318
Visitors in total          30,636 across 2 variants
Days of traffic needed     383
Planned run time           55 full weeks
Verdict                    Too long. Test a bolder change, a higher traffic page,
                           or ship the fix and compare before and after.
```
