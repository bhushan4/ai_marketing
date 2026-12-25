---
name: ad-creative
description: Audit existing ads by underlying idea, generate concepts that are truly different from each other, and plan image and video production from cheap stills upward. Use for Meta, TikTok or other paid social creative, ad concepts, creative testing plans, or AI-generated ad production.
---

# Ad creative

Ad platforms increasingly choose the audience from the ad itself, so variety of ideas does the work that targeting used to do.

## 1. Count ideas, not ads

Take the last 30 ads and group them by idea. Two ads differ only if they have a different **person**, **reason to buy** or **format**. New colours, crops or synonyms are the same idea. The source booklet notes that Meta groups lookalike ads, so 50 versions of one headline get roughly one real chance.

Report the number of groups. Under eight, write new ideas before making any more versions.

## 2. Know the odds

The booklet cites a Motion study of 578,750 Meta ads in which about 5% became winners (ten times the account's median spend, and at least $500). If each idea had an independent 5% chance, the chance of at least one winner is `1 − 0.95^n`:

| Ideas | 5 | 10 | 20 | 40 |
|---|---|---|---|---|
| Chance | 23% | 40% | 64% | 87% |

Use the account's own hit rate if it has enough history. Independence is an assumption, so treat these as rough. Aim for about 20 real ideas without lowering the bar.

## 3. Write concepts

Start from hooks that already won for free (`content-from-recording`) and angles with proof (`angle-positioning`). For each concept give: idea ID, person, reason to buy, format, first two seconds or first line, the proof shown, and why it differs from every other concept on the list. Delete any concept you cannot tell apart.

## 4. Produce cheaply

1. Make about ten stills. Pick two. Animate only those.
2. Match the tool to the shot. The booklet's suggestions, as of December 2026:

   | Shot | Suggested |
   |---|---|
   | Your product in a new scene | Nano Banana 3 |
   | Realistic still | GPT Image 2.5 |
   | One long take | Kling 4.0 |
   | Person talking, with sound | Veo 3.1 |
   | Scripted presenter | HeyGen, Arcads |
   | The real product | A screen recording, never generated |

   These age quickly. Check what is current before relying on them.
3. Name files with the `idea-ledger` pattern.

## Lines not to cross

- An AI presenter may explain the product. An AI "customer" with an invented story is a fake testimonial; US FTC rules prohibit those, and EU consumer law bans fake reviews and endorsements too.
- Never let a model invent product screens, results or features.
- Label AI-generated people and scenes where the platform or law requires it.

## Output

The idea count, the concept list, the production plan and the named files. Upload ads **paused** if you have access; a person switches them on and sets the budget. Then use `ad-budget-rules`.
