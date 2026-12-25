---
name: idea-ledger
description: Give each campaign idea one ID, carry it through links, ad names, pages and the CRM, and build the table that shows spend and payback per idea across channels. Use for UTM naming, campaign tracking, attribution setup, or questions like "which campaign actually brought in customers".
---

# Idea ledger

One idea gets one ID, used everywhere. Without it, the ad, the email and the landing page each have their own name and nobody can say which idea brought in a customer.

## ID format

Two capital letters and three digits, for example `DC007`. The letters name the product or audience; the number only goes up. Never reuse an ID, even for an idea that was dropped.

| Where | Pattern | Example |
|---|---|---|
| Link | `utm_campaign=<ID>` | `utm_campaign=DC007` |
| Ad name | `<ID>_<slug>_<format>_v<n>` | `DC007_noshows_video_v2` |
| Landing page | `?c=<ID>` | `/dentists/no-shows?c=DC007` |
| CRM deal | a "first idea" field | `DC007` |

`scripts/idea_id.py` builds and checks these:

```bash
# all the names for one idea
python scripts/idea_id.py names DC007 --slug noshows --format video --version 2 \
  --url https://example.com/dentists/no-shows --source meta --medium paid

# add an `idea` column to an export, reading the ID from a text column
python scripts/idea_id.py tag ads.csv --column ad_name --ledger ledger.csv > tagged.csv
```

`tag` writes `unknown` when a name has no ID, has more than one, or has one missing from the ledger. Leave it that way. An honest "unknown" row shows how much tracking is broken; a guessed ID hides it.

## The first table to build

`references/schema.sql` (PostgreSQL) holds the tables, an `ideas_by_month` view and the payback query. Adapt names to the warehouse in use.

**Payback** is the margin earned from new customers in their first 60 days, divided by what was spent to get them. Above 1.0, the money came back.

When reporting it:

- Use margin, not revenue.
- Customers who joined under 60 days ago have not finished paying back. The query counts them as `immature`; say so next to the number and do not rank a young idea against an old one.
- Ideas with no spend have no payback figure. Show their customers and margin instead of a zero or infinity.
- Always show the `unknown` row.

## Steps

1. List live campaigns and assign each an ID. Two campaigns making the same promise to the same person are one idea.
2. Create `ledger.csv` with `idea,name,person,promise,status,started_on`.
3. Rename or tag existing links, ads and pages. Produce the list of changes and get approval before touching live ads, since renaming can affect reports others rely on.
4. Add the hidden `c` field to forms and the "first idea" field in the CRM. Set it once at first touch and never overwrite it.
5. Load spend and customers, build the view, and reconcile total spend against the ad platforms' own totals before showing anyone the result.
