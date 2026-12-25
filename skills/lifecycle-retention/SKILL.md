---
name: lifecycle-retention
description: Find where new customers get stuck, design emails that fire on behaviour and stop when the job is done, write a weekly proof-of-value message, and feed cancel reasons back into campaigns. Use for onboarding, activation, lifecycle or drip email, churn reduction, and referral or review requests.
---

# Lifecycle and retention

Fixing the first week is often the cheapest growth available, because a customer who leaves within 60 days usually cost more than they paid.

## 1. Define activation

The first moment a customer gets what they came for. Make it an event you can query, such as "first reminder answered by a patient", not "logged in".

## 2. Map the path and the gaps

Read every support ticket from customers in their first 14 days (at least the last 20). Lay out signup → setup → activation → habit → referral, and mark where people stall, with counts. Two or three problems will usually account for most of it.

Fix the most common one in the product or setup if possible. An email about a confusing screen is second best.

## 3. Write emails around events

| When they | Send | Stop when |
|---|---|---|
| Signed up but have not set up after a day | The single next step, with a short video | They set it up |
| Got their first result | What happened and what to do next | They have seen it |
| Went quiet for ten days | A real question from a real person | They reply or return |
| Had a great week | One request for a review or referral | You have asked once |
| Cancelled | A question about what they had hoped for | They answer |

Every email needs a trigger, a stop condition and an owner for replies. Check the stop condition at send time, not when the email is queued. Cap how many a customer can get per week. Respect marketing consent and include an unsubscribe link.

## 4. Show them it is working

People cancel what they forget. Send a short weekly message built from that customer's real numbers, for example: "38 reminders sent this week. 5 patients rebooked instead of not showing up."

- Pull numbers with a query. The model writes the sentence, never the figure.
- Skip the message when data is missing. For a quiet week, say something honest and helpful.
- Ask for a referral straight after a good week.

## 5. Send what you learn upstream

Record each cancel reason next to the customer's first idea ID. When customers from one idea keep leaving, the promise was wrong: propose an entry for `marketing-brain/failed.md`, lower that angle's score in `angle-positioning`, and recommend stopping its ads.

## Output

The activation event, the path with stall counts, the event table with drafted emails, the weekly message template with its query, and a table of cancel reasons by idea ID. A person approves before any of it goes live.
