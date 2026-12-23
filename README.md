# Converted · Claude CRO Skills and Agents

Claude CRO skills for Claude Code that turn more of your visitors into customers. You get 15 conversion rate optimization skills and 6 agents for CRO audits, landing page optimization, A/B testing, form and checkout fixes, pricing pages and trust signals. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 15](https://img.shields.io/badge/skills-15-brightgreen.svg)](#the-15-cro-skills)
[![Agents 6](https://img.shields.io/badge/agents-6-brightgreen.svg)](#the-cro-agent-team)

**Who it is for.** Founders, marketers, ecommerce store owners, freelancers and agencies who already have traffic and want more leads and sales from it.

**What you get.**

- A CRO audit of any page or funnel with every fix ranked by impact and effort
- Research that shows where visitors leave and why, in their own words
- Landing pages, headlines and proof rebuilt around what the visitor was promised
- Form, sign up, product page and checkout fixes that cut abandonment
- A/B tests planned with the right sample size and read without fooling yourself
- A check that keeps urgency and pricing honest
- No paid CRO tool needed to start, and nothing changed on your site without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/converted-cro-claude-skills
/plugin install converted-cro@converted-cro
```

Then just ask. "Audit example.com/pricing for conversions", "Why do people abandon our checkout" or "How long should this A/B test run". Claude picks the right CRO skill by itself.

Prefer plain files? Copy the skills and agents into your Claude folder instead.

```
git clone https://github.com/threadali/converted-cro-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r converted-cro-claude-skills/skills/* ~/.claude/skills/
cp converted-cro-claude-skills/agents/*.md ~/.claude/agents/
```

## The 15 CRO skills

The skills follow one loop. Find the leak, fix what is plainly broken, test what is uncertain, keep what you learn.

```mermaid
flowchart LR
  A[Research] --> B[Fix]
  B --> C[Test]
  C --> D[Learn]
  D --> A
```

### CRO audit and conversion research skills

| Skill | Ask it to |
|---|---|
| `cro-audit` | Audit a page or funnel and rank every fix by impact and effort |
| `conversion-research` | Find where visitors leave and why, from funnel counts, recordings, polls and reviews |
| `experiment-roadmap` | Turn ideas into a ranked plan of fixes and tests that fits your traffic |

### Landing page optimization skills

| Skill | Ask it to |
|---|---|
| `landing-page-optimization` | Rebuild a campaign page so it keeps the promise of the ad that sent the visitor |
| `value-proposition` | Write a headline and first screen a stranger understands in five seconds |
| `trust-signals` | Match reviews, results and guarantees to each doubt and place them where they count |
| `pricing-page-optimization` | Make plans easy to tell apart and the billed amount plain |
| `popup-optimization` | Plan popups and exit intent offers that collect emails without annoying people |

### Form, signup and checkout optimization skills

| Skill | Ask it to |
|---|---|
| `form-optimization` | Decide keep, cut or ask later for every field and fix errors that lose leads |
| `signup-flow-optimization` | Shorten sign up and count success at first use and payment |
| `product-page-optimization` | Fix images, delivery and returns information, reviews and the buy box on a store |
| `checkout-optimization` | Cut cart abandonment step by step and plan the recovery messages |
| `dark-pattern-check` | Catch fake urgency, hidden fees and unfair flows and write the honest version |

### A/B testing skills

| Skill | Ask it to |
|---|---|
| `ab-test-design` | Write the hypothesis, pick the metric and work out sample size and run time before launch |
| `ab-test-analysis` | Check the test was valid, read the lift and decide ship, drop or run again |

## A/B test sample size and significance calculators

Two small scripts ship inside the testing skills. They use the Python standard library only, so there is nothing to install. Claude runs them for you, or you can run them yourself.

```
$ python skills/ab-test-design/scripts/sample_size.py --baseline 0.03 --mde 0.20 --daily-visitors 1500
Baseline conversion rate   3.00%
Rate the test can detect   3.60% (relative change +20%)
Confidence and power       95% and 80%
Visitors per variant       13,914
Visitors in total          27,828 across 2 variants
Days of traffic needed     19
Planned run time           3 full weeks
Verdict                    Feasible. Fix the end date now and do not stop early.
```

```
$ python skills/ab-test-analysis/scripts/ab_significance.py --visitors-a 10480 --conversions-a 314 --visitors-b 10391 --conversions-b 372
Control A                  314 of 10,480 = 3.00%
Variant B                  372 of 10,391 = 3.58%
Relative lift              +19.5%
Difference in points       +0.58 (95% interval +0.10 to +1.07)
z score and p value        2.37 and 0.0180
Traffic split              50.2% to A, planned 50.0% (ratio check p 0.5379)
Verdict                    B is ahead at 95% confidence. Ship only if the planned
                           sample was reached and the guardrail metrics held.
```

## The CRO agent team

Talk to `cro-lead`. It plans the job and hands parts to the conversion researcher, landing page optimizer, form and checkout specialist, A/B test designer and results analyst, then checks their work and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

The agent team is new and the full hand off has not been tested end to end yet. If a hand off stalls, ask the specialist or the skill directly and open an issue.

## A worked example

One request to the `cro-audit` skill about a made up plumbing landing page. It gets 2,400 visitors a month from Google Ads and 31 quote requests. The ad promises an emergency plumber in 60 minutes and the page opens with a welcome line. The owner asked whether to A/B test a new headline.

Three of the eight findings it returned, unedited.

| # | Area | Finding | Evidence | Fix | Impact | Effort | Pile |
|---|---|---|---|---|---|---|---|
| 1 | Message match | The ad says "60 minutes" but the headline says "Welcome" | Described | Headline repeats the promise | 5 | 1 | Fix now |
| 2 | Call to action | Call, Quote and Blog buttons are the same size | Described | Call is the main button, Quote second, Blog removed | 5 | 1 | Fix now |
| 4 | Trust | 212 reviews at 4.8 are not on the page | Described | Star rating near the headline, 3 real quotes near the form | 4 | 1 | Fix now |

It also said no to the A/B test. With that little traffic a headline test would need about a year, so it told the owner to ship the fixes together and compare four weeks before with four to six weeks after. It listed what it could not check and asked whether the 60 minute promise is true everywhere before putting it in a headline. The full reply is in [docs/examples/first-cro-audit.md](docs/examples/first-cro-audit.md).

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked instead of guessing. It never invents a benchmark, a review or a number, and it never promises a lift. Suggestions stay suggestions until you confirm them. Nothing is launched, published or sent for you.

## FAQ

### What is conversion rate optimization?

Conversion rate optimization, or CRO, is the work of getting more of the people who already visit a site to take the action that matters, such as buying, booking or sending a form. You find where visitors drop out, fix the cause and measure the change.

### Can Claude do a CRO audit of my landing page?

Yes, when it follows a method. Without one it gives general tips. The `cro-audit` skill gives Claude seven areas to check, an evidence ladder and an output format, so the audit comes back as a ranked table with real proposed wording.

### What is a good conversion rate?

It depends on the offer, the price and where the traffic comes from, so an outside average tells you little. These skills compare a page with its own past and with other pages on the same site. They never make up a benchmark.

### How much traffic do I need for A/B testing?

More than most people expect. A page that converts at 3 percent needs about 13,900 visitors in each version to detect a 20 percent lift. `ab-test-design` works out your number and tells you plainly when to skip the test and ship the fix instead.

### How long should an A/B test run?

Until it reaches the sample size set before launch, in whole weeks, and at least two of them. Stopping on the first good day is the most common way to get a false winner.

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that tells Claude how to do one job. Claude reads the short description of each skill and loads the full method only when your request needs it. Install this set with the two plugin commands above or copy the folders into `~/.claude/skills`.

### Does it work with Shopify, WooCommerce, Webflow or WordPress?

Yes. The skills work from the page, the flow and your numbers, not from a platform plugin. They say which fixes your platform's checkout allows and which need a developer or a higher plan.

### Do I need a paid CRO or A/B testing tool?

No. The audits work from live pages and the numbers you paste. If you have analytics, recordings or a testing tool, the skills use what you share. The two calculators run on plain Python.

### Does it work outside Claude Code?

The plugin install is for Claude Code. Each skill is a standard `SKILL.md` folder, so the same folders work anywhere Claude skills are supported. The agents need Claude Code.

### Will it change anything on my site?

No. Every skill returns a plan, a draft or a table for you to review. You apply it.

### Is it free?

Yes. The skills are MIT licensed. You only need your own Claude plan.

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Page One](https://github.com/threadali/page-one-seo-claude-skills) | SEO from first audit to page one |
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | AEO and getting named in AI answers |
| [Click Magnet](https://github.com/threadali/click-magnet-ads-claude-skills) | Paid ads |
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Measured](https://github.com/threadali/measured-analytics-claude-skills) | Analytics and conversion tracking |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Pixel Perfect](https://github.com/threadali/pixel-perfect-design-claude-skills) | Design |
| [Ship It](https://github.com/threadali/ship-it-webdev-claude-skills) | Web development |
| [Feed Worthy](https://github.com/threadali/feed-worthy-social-claude-skills) | Social media content |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |

## Why I built this

I run an SEO and marketing agency, and traffic that does not convert is the most expensive problem our clients have. This set holds the checks worth running before anyone touches a page or calls a test a winner. I wanted Claude to work that way, with honesty about what the numbers can and cannot show.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
