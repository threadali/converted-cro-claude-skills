---
name: checkout-optimization
description: Cut cart and checkout abandonment on an online store, with a step by step walk through of cart, account, details, delivery, payment and confirmation, the fix for each leak, and a recovery plan for shoppers who leave. Use when asked for checkout optimization, checkout CRO, cart abandonment, abandoned cart recovery, why shoppers leave at checkout, guest checkout, shipping cost surprises, payment methods, one page checkout, Shopify or WooCommerce checkout fixes, or how to raise ecommerce conversion rate at the last step.
metadata:
  version: 1.0.0
---

# Checkout optimization

Someone with items in a cart has already decided to buy. Every loss after that point is caused by the checkout. This skill walks each step as a shopper, finds where people leave and returns the fixes in order of money recovered.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in five lines)
1. The store platform and whether the checkout is hosted by the platform or custom. This decides what can be changed.
2. The steps from cart to confirmation.
3. Countries sold to, currencies and the payment methods offered.
4. Numbers if any. Carts, checkouts started, each step reached, orders, failed payments, split by device.
5. Delivery and returns terms as they are today.

## The method
1. **Buy something.** Go from product page to the payment step on a phone, as a new customer, with a real address format for the main market. Stop before paying unless the person provides a test mode.
2. **Lay out the step counts.** The step with the largest loss in orders comes first. A high failed payment rate is a separate problem from people leaving.
3. **Check each step** against the table.
4. **Check the whole flow.** Distractions, speed, errors, and whether a shopper can go back without losing the cart.
5. **Plan recovery** for those who still leave.
6. **Rank the fixes** by orders likely recovered against effort, and say which need the platform's higher plan, an app or a developer.

## Step by step
| Step | What good looks like |
|---|---|
| Cart | Items can be edited. The total includes delivery and tax, or an honest estimate with a way to get the exact figure. Delivery date shown. One clear button to continue. The discount code field is a small link, not an empty box that sends people off to hunt for codes |
| Account | Guest checkout is the first and largest option. An account is offered after the order, with one click |
| Details | The fewest fields that deliver the order. Address lookup. Billing same as delivery by default. Autofill and the right phone keyboards |
| Delivery | Each option with its cost and date. A free delivery threshold shown as "add 6.00 more for free delivery" |
| Payment | The methods shoppers in that country expect, including wallets and local methods. Card fields with a number keyboard. Declines explained in plain words with the details kept. The final total always visible |
| Review | Order, address, delivery and total on one screen with edit links. The button says "Pay 49.00" or "Place order" |
| Confirmation | Order number, what happens next and when, how to change or cancel, then the account offer |

## The whole flow
- Remove the store menu and promotions inside checkout. Keep a way back to the cart.
- Show where the shopper is ("2 of 3").
- Keep the cart when the shopper leaves and returns, on the same device at least.
- Errors appear beside the field and never clear the form.
- Trust marks sit beside the payment fields. One line on returns sits beside the total.

## Recovery
- Send cart reminders only to shoppers who gave an email or number and only where consent rules allow it.
- A common starting sequence is one message after about an hour, one after a day and one after three days. Show the cart, answer the most common doubt, link straight back to the cart.
- Use a discount last, if at all. Shoppers learn to abandon carts to get one.
- Ask one question in the last message. "What stopped you?" The answers feed `conversion-research`.

## Rules that matter
- The first price a shopper sees must be a price they can actually pay. No fee appears for the first time at the last step.
- Never force an account before purchase.
- Never pre tick paid extras, insurance or donations.
- Never fake stock levels or timers in the cart. `dark-pattern-check` has the honest versions.
- Payment changes are tested with real cards in test mode on every method before going live, and the failed payment rate is watched for a week after.
- Say plainly when a fix is not possible on the platform's hosted checkout.
- Never promise a recovery rate.

## Output format
1. Verdict in three sentences with the biggest leak.
2. The step table with counts when supplied, pass or fail per check and the fix.
3. The ranked fix list. Fix, step, evidence, impact, effort, who can make the change.
4. The recovery sequence with timing and the draft message for each.
5. What to measure. Step to step completion, failed payment rate and orders per cart, by device and payment method.

## Related skills
`product-page-optimization` (before the cart), `form-optimization`, `trust-signals`, `dark-pattern-check`, `ab-test-design`.

## Limits
Say whether you walked the live checkout and how far, which device and country settings you used, that payment itself was not tested unless a test mode was provided, and which platform limits you assumed.
