---
name: landing-page
description: Build or review a landing page for one campaign idea so that it keeps the promise made by the ad, post or email, and plan tests that can actually be read at low traffic. Use for campaign pages, homepage alternatives, conversion reviews, and A/B test planning.
---

# Landing page

Each strong idea gets its own page. The page finishes what the ad started.

## Inputs

The campaign brief (quote, person, proof, offer, ID), the ad or email that leads here, and the main objections from sales calls. If there is no proof to show, say so before building; a page cannot fix that.

## The page

| Part | Source |
|---|---|
| Headline | The customer's own sentence |
| First thing seen | The proof: a recording, a real screen, a before and after |
| Three questions answered | The top objections from sales calls |
| One button | The same promise, in the same words, as the link they clicked |
| Hidden field | The idea ID, saved to the CRM as "first idea" |

Leave out site navigation, second offers and stock claims. Use real product screens, never invented ones, and only testimonials the customer agreed to.

## Build

1. Keep the site in version control. Work on a branch and propose the change with a preview link; a person approves the release.
2. Read the ID from the `c` URL parameter, validate it against `^[A-Z]{2}[0-9]{3}$`, and store `unknown` if it does not match. Do not write raw URL input into the page or CRM.
3. Check it on a phone-sized screen with a throttled connection before sending traffic. Compress or drop whatever makes the first view slow.
4. Submit a test lead and confirm the ID reaches the CRM.
5. Add the consent and privacy text that the visitors' region requires.

## Review an existing page

Read the ad, then the page, as the person in the brief. Report in order: does the headline continue the ad, is proof visible without scrolling, are the real objections answered, is there one clear action, does the ID survive the form. Give the replacement text, not only the criticism.

## Testing

Test things big enough to matter: a different promise, a different proof, a different price. Most companies lack the traffic to learn anything from button colours.

Before starting, write down the expected result and the number of signups needed to believe it. Calculate that number from the current conversion rate and the smallest lift worth having. If it would take longer than a month or two, do not run the split test. Show the page to five customers and ask what they think it sells.
