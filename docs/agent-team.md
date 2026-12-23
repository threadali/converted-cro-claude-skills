# The agent team

A team of Claude Code agents that work like a real CRO agency. You talk to the CRO lead. The lead plans the work, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is launched, published or changed on your site without your approval.

The team is new and the full hand off has not been tested end to end yet. If a hand off stalls, ask the specialist or the skill directly and open an issue.

| Agent | Does | Skills it uses |
|---|---|---|
| `cro-lead` | Plans, hands off, checks and reports back | all, through the team |
| `conversion-researcher` | Finds where and why visitors leave | conversion-research, cro-audit |
| `landing-page-optimizer` | Audits and rebuilds marketing pages | cro-audit, landing-page-optimization, value-proposition, trust-signals, pricing-page-optimization, popup-optimization |
| `form-checkout-specialist` | Cuts abandonment in forms, sign up, product pages and checkout | form-optimization, signup-flow-optimization, product-page-optimization, checkout-optimization, dark-pattern-check |
| `ab-test-designer` | Ranks ideas and designs each test | experiment-roadmap, ab-test-design |
| `results-analyst` | Reads results and keeps the log | ab-test-analysis, experiment-roadmap |

## How a job flows
1. You ask the lead, for example "get more quote requests from this page".
2. The lead restates the brief in five lines and plans the tasks.
3. Each specialist gets a short brief with the goal, inputs, scope and what done looks like.
4. The lead checks each result and sends back anything with a gap.
5. You get one answer with the conclusion first, then the ranked fixes or the test plan, then open questions with a recommended answer for each.

## Hand-off rules every agent follows
- Specialists draft. You approve. Nothing is launched, published, sent or changed by an agent.
- Missing data is marked "not provided" or "not checked", never guessed.
- No invented reviews, numbers or benchmarks, and no promised lifts.
- A request for pressure tactics gets one plain warning and the honest version, then the decision is yours.
