# How to use this project, from 0 to 100

This guide takes you from an empty setup to a running marketing system. You do not need to be a developer. You need to copy a few commands, answer questions about your business, and approve what Claude drafts.

**Contents**

- [What this project does](#what-this-project-does)
- [The whole plan on one page](#the-whole-plan-on-one-page)
- [What you need](#what-you-need)
- [Part 1: Set up (0 to 10)](#part-1-set-up-0-to-10)
- [Part 2: Foundation (10 to 25)](#part-2-foundation-10-to-25)
- [Part 3: Research and message (25 to 45)](#part-3-research-and-message-25-to-45)
- [Part 4: Build the campaign (45 to 60)](#part-4-build-the-campaign-45-to-60)
- [Part 5: Launch (60 to 80)](#part-5-launch-60-to-80)
- [Part 6: Keep customers and decide (80 to 100)](#part-6-keep-customers-and-decide-80-to-100)
- [Your weekly routine after that](#your-weekly-routine-after-that)
- [If something goes wrong](#if-something-goes-wrong)
- [Words used here](#words-used-here)

---

## What this project does

It gives Claude 19 marketing skills. A skill is a written set of instructions for one job, such as finding customer quotes or planning a campaign. You ask in plain English, and Claude follows the matching skill.

Everything follows one loop:

```
Learn what customers say  →  pick ONE idea  →  give it an ID  →  build and launch it
        ↑                                                              ↓
        └────────  keep, change or stop  ←  measure what came back  ←──┘
```

| Claude does | You do |
|---|---|
| Reads reviews and finds patterns | Supply the information and correct mistakes |
| Drafts pages, posts, ads and emails | Approve, edit and publish |
| Calculates which ads to pause or keep | Set budgets and spend the money |
| Writes the review memo | Decide: keep, change or stop |

**What it does not do:** it does not post, send email or buy ads for you. It does not guarantee sales. It is not legal advice.

---

## The whole plan on one page

| Progress | Step | Skill | You end up with | Rough timing |
|---|---|---|---|---|
| 0–10 | 1. Install | none | Claude knows the skills | Day 1 |
| | 2. Connect review data (optional) | `market-data` | A working key | Day 1 |
| 10–25 | 3. Describe the company | `marketing-brain` | Six short files | Days 1–2 |
| | 4. Find the weakest area | `marketing-system-audit` | One thing to fix first | Day 2 |
| | 5. Start tracking | `idea-ledger` | A list of ideas with IDs | Day 2 |
| 25–45 | 6. Collect reviews | `market-data` | Up to 200 reviews | Week 1 |
| | 7. Find real quotes | `customer-research` | Checked quotes, grouped | Week 1 |
| | 8. Pick one message | `angle-positioning` | One angle, four lines | Week 2 |
| 45–60 | 9. Write the brief | `one-idea-campaign` | A brief and a two-week plan | Week 2 |
| | 10. Build the page | `landing-page`, `free-tool-builder` | A page ready to publish | Week 3 |
| | 11. Make content and ads | `content-from-recording`, `ad-creative` | Posts, hooks and ad concepts | Week 3 |
| 60–80 | 12. Launch for free | `social-listening` | The hooks that people respond to | Week 4 |
| | 13. Reach out | `signal-outbound`, `partner-finder` | Emails and partners to approve | Weeks 4–5 |
| | 14. Test paid ads | `ad-budget-rules` | Wait, pause, keep or scale | Week 5 onwards |
| 80–100 | 15. Keep customers | `lifecycle-retention` | Emails tied to behaviour | Week 5 onwards |
| | 16. Get found | `search-pages`, `ai-visibility-tracker` | Better pages, weekly tracking | Week 5 onwards |
| | 17. Decide | `marketing-review` | Keep, change or stop | Day 14, then after 60 days |

The timings are estimates for one person working part-time. Your approvals and publishing usually take longer than the drafting.

**Short on time?** Do steps 1, 3, 5, 7, 8, 9 and 12. That gets one tested message in front of people for free.

---

## What you need

| Item | Required? | Cost |
|---|---|---|
| Claude Code | Yes | A paid Claude plan or API usage |
| Python 3.9 or newer | Yes, for the scripts | Free |
| Git | Yes, to download the project | Free |
| A website, or somewhere to publish a page | From step 10 | Often free; a domain has a yearly fee |
| A Monid account, to pull reviews | No, you can paste reviews in | Pay per call; $1 free credit advertised in December 2026 |
| An ad budget | Only for step 14 | See the calculation there |

> **Keep your company's information private.** The original of this repository is public. If you save company files, quotes or results in a copy of it, make that copy a **private** repository, or do not commit those files.

---

## Part 1: Set up (0 to 10)

### Step 1. Install the skills

**Goal:** Claude can use the skills.

1. Open a terminal and download the project:

   ```bash
   git clone https://github.com/bhushan4/ai_marketing.git
   cd ai_marketing
   ```

   Already have it? Just go to its folder with `cd`.

2. Check Python, then run the tests:

   ```bash
   python3 --version
   python3 -m unittest discover tests
   ```

   You should see version 3.9 or higher, then `OK`.

3. Copy the skills to where Claude looks for them. This replaces any skill there with the same name:

   ```bash
   mkdir -p ~/.claude/skills
   cp -R skills/* ~/.claude/skills/
   ```

4. Start a **new** Claude Code session in the `ai_marketing` folder. Always work from this folder, so Claude can find your settings and files.

5. Type:

   > Which marketing skills do you have?

**Done when:** Claude lists skills such as `marketing-brain` and `customer-research`.

If you edit a skill or download an update, repeat number 3 and start a new session.

### Step 2. Connect review data (optional)

**Goal:** Claude can fetch public reviews, Reddit threads and competitor ads. Skip this if you would rather paste reviews in yourself.

1. Create an account and an API key at [app.monid.ai](https://app.monid.ai/access/api-keys). The key is shown only once.
2. Create your settings file. The `-n` stops it from replacing one you already have:

   ```bash
   cp -n .env.example .env
   ```

3. Open `.env` in an editor and fill in the key:

   ```
   MONID_API_KEY=your-key-here
   MONID_MAX_COST_PER_RUN=0.05
   ```

4. Test it. This is free:

   ```bash
   python3 skills/market-data/scripts/monid.py check
   ```

**Done when:** it prints `key works` with your balance.

> **Protect the key.** Never paste it into a chat, a screenshot or `.env.example`. Git ignores `.env`, so it will not be committed.
>
> **About the limit.** `0.05` refuses any single run *estimated* above 5 cents. Tools that charge per result can end slightly higher, and it does not limit your total.

---

## Part 2: Foundation (10 to 25)

The examples from here use **DinnerBox**, a made-up meal-kit company. All its numbers are invented.

### Step 3. Describe the company

**Goal:** Claude writes as if it knows your business, not like a generic AI.

1. Record yourself explaining the company for about 20 minutes and get a transcript. No recording? Let Claude interview you.
2. Type one of these:

   > Create a marketing brain from this transcript: [paste it, or give the file path]

   > Create a marketing brain for my company. Interview me, one file at a time.

3. Check the drafts, correct them, then tell Claude to save.

**You get** a `marketing-brain/` folder:

| File | Contains | DinnerBox example |
|---|---|---|
| `start-here.md` | What you sell, to whom, this quarter's priority | Meal kits for busy parents |
| `customers.md` | Who stays, who leaves and why | Families stay; single people leave after the discount |
| `offers.md` | Prices and promises you may and may not make | "Skip any week" is allowed; "healthiest" is not |
| `voice.md` | Five pieces you like, five you rejected, and why | Real emails, not words like "friendly" |
| `opinions.md` | What you believe that competitors dispute | "Deciding is harder than cooking" |
| `failed.md` | What you tried, when, and why it stopped | 60% off the first box, March: most left |

**Done when:** you agree with every line. Three true lines beat a page of filler. Leave gaps empty rather than guessing.

### Step 4. Find the weakest area

**Goal:** know what to fix first.

> Audit my marketing system. We use [list your tools: website, email tool, ads, spreadsheet, payment system].

Claude checks five layers from the bottom up: data, brain, agents, channels and measurement. It recommends **one** next step.

**Done when:** you know your lowest weak layer. If you have no tracking at all, the next step matters most.

### Step 5. Start tracking ideas

**Goal:** know later which idea brought in which customer.

Every idea gets one ID: two capital letters and three digits, such as `DB001`. The same ID goes on every link, ad and page for that idea.

1. Type:

   > Set up an idea ledger for my company. Our prefix is DB.

2. When you have an idea, create its names and links:

   ```bash
   python3 skills/idea-ledger/scripts/idea_id.py names DB001 \
     --slug deciding --format video \
     --url https://example.com/dinner --source meta --medium paid
   ```

3. Ask whoever runs your website to do two things:
   - Save the `c` value from the link in a hidden form field.
   - Store it on the customer record as "first idea", set once and never overwritten.

A spreadsheet is enough to begin. If you have a PostgreSQL database, use [the table setup](skills/idea-ledger/references/schema.sql).

**Done when:** `ledger.csv` exists, and a test signup shows its ID on the customer record. If you have no website yet, do that test in step 10.

---

## Part 3: Research and message (25 to 45)

### Step 6. Collect reviews

**Goal:** up to 200 honest reviews of you and your competitors.

First write down the question. "Why do people cancel meal kits?" is useful. "Get me some data" is not.

**Option A: free, by hand.** Make a folder, and save each review as its own text file:

```bash
mkdir -p research/dinnerbox/sources
```

Leave out names, emails and phone numbers. Your own support tickets and sales calls are even better than reviews, if you are allowed to use them.

**Option B: with Monid.** Type:

> Use market-data to pull Trustpilot reviews of [competitor]. The question is why people cancel. Save the work in research/dinnerbox. Show me the price before you run anything.

Claude looks up the live price, asks you, pulls one page, checks it, then converts it into one file per review. Emails, phone numbers and @handles are masked. Names written inside a review are not, so look for those.

Mix the star ratings: 1–2 stars show the broken promise, 3 stars the trade-off, 4–5 stars the reason to buy.

**Done when:** `research/dinnerbox/sources/` holds your reviews. Delete anything in `raw/` afterwards, because it contains usernames.

> Public reviews are still covered by each website's terms and by privacy law. Have someone qualified check before you use them commercially.

### Step 7. Find real quotes

**Goal:** the exact words customers use, proven to be real.

1. Type:

   > Use customer-research on research/dinnerbox/sources and find why people join and why they cancel.

2. Claude saves exact sentences to `quotes.csv` and checks each one against its source. You can run the check yourself:

   ```bash
   python3 skills/customer-research/scripts/verify_quotes.py \
     research/dinnerbox/quotes.csv --sources research/dinnerbox/sources
   ```

3. Claude groups the quotes into **angles**. An angle is one reason to buy for one kind of person.
4. Tell Claude what looks wrong. Expect three or four rounds.

**Done when:** every quote passes, and you have a table of angles showing how many *different* customers raised each one.

### Step 8. Pick one message

**Goal:** one idea worth building.

> Use angle-positioning to score these angles and write four-line positioning for the best one.

Each angle gets 1 to 5 on three questions, multiplied together:

| Angle | Heard often? | Can we prove it? | New for us? | Score |
|---|---|---|---|---|
| Stop deciding what's for dinner | 5 | 4 | 4 | **80** |
| Healthiest meals | 5 | 1 | 5 | 25 |

The second loses because there is no proof. If the winner has no proof, get proof before going further.

Then show the four lines to **five real customers** and ask, "What do you think we sell?" If they use a better word, take theirs. Claude cannot do this part for you.

**Done when:** you have one angle, four lines, proof, and feedback from real people. Give the angle its ID in `ledger.csv`.

---

## Part 4: Build the campaign (45 to 60)

### Step 9. Write the brief

**Goal:** one page that everything else is built from.

> Use one-idea-campaign to write the brief and two-week plan for DB001.

The brief needs all five parts:

| Part | DinnerBox example |
|---|---|
| Quote | "By 5pm I can't make one more decision" |
| Person | Working parent, two kids, weeknights |
| Proof | Unedited video of a parent cooking a kit, with a timer |
| Offer | Try one box; skip or cancel any time |
| ID | `DB001` |

Claude then plans each channel. Pick about **four strong channels**, not ten weak ones.

**Before launch, write down what result means keep, change or stop.** For example: "Keep if at least one hook gets three times our usual views and 20 people sign up." Deciding this later makes it easy to fool yourself.

**Done when:** all five parts are filled in, and each task has a date and an owner.

### Step 10. Build the page

**Goal:** a page that keeps the promise your ad or post made.

> Use landing-page to build the page for DB001.

The page should have the customer's words as the headline, the proof visible straight away, answers to the top three objections, and one button.

Optional, if buyers often ask "what would this cost me?":

> Use free-tool-builder to suggest three small calculators for our customers.

Before publishing, check that:

- [ ] It works and loads quickly on a phone
- [ ] Every claim is true
- [ ] A test signup arrives with the ID `DB001`
- [ ] Privacy and consent text is in place

**Done when:** the page is live and all four boxes are ticked.

### Step 11. Make content and ads

**Goal:** posts to test for free, and ad ideas for later.

1. Record 30 to 60 minutes of the founder answering customers' most common questions. Then type:

   > Use content-from-recording on this transcript. List the ideas first and let me choose.

2. Ask for ten **hooks**. A hook is the first line of a post, or the first two seconds of a video:

   > Write ten hooks for DB001 that take different approaches, not just different words.

3. Ask for ad concepts:

   > Use ad-creative to write concepts for DB001. Each needs a different person, reason or format.

Claude writes scripts and concepts. Finished video means filming it or using a separate video tool.

**Done when:** you have approved ten hooks and your first posts. Never use an invented person as a "customer".

---

## Part 5: Launch (60 to 80)

### Step 12. Launch for free first

**Goal:** learn which hook works before paying for traffic.

| Days | Do this |
|---|---|
| 1–3 | Post different hooks |
| 2–4 | Publish the page and free tool |
| 4–7 | Publish short videos |
| 6–14 | Send approved outreach (step 13) |
| 7–14 | Start ads, using only winning hooks (step 14) |
| 8–9 | Email old leads who agreed to hear from you |
| 14 | Decide: keep, change or stop |

Record each hook in `hooks.csv` with these columns:

```
idea,hook,platform,date,views,saves,replies
```

**A winner gets at least three times your usual views on that platform.** If nothing stands out by day 6, keep testing for free and do not buy ads yet.

Find conversations to join as well:

> Use social-listening to find people describing this problem, and draft replies for me to post.

Post replies yourself and say that you work for the company.

**Done when:** at least one hook is a clear winner.

### Step 13. Reach out

**Goal:** start conversations with people who have a reason to care now.

**If you sell to businesses:**

> Use signal-outbound to find companies that recently [opened a location / started hiring for a role], and draft one email each.

**For any business:**

> Use partner-finder to work out who our customers ask before buying.

Ask your last ten customers, "Who did you talk to before you bought this?" Contact anyone named twice.

Approve every message before you send it. Email rules differ by country, and some require consent first, so check before sending.

**Done when:** your first messages are sent and replies are being tracked.

### Step 14. Test paid ads

**Goal:** spend a small, planned amount to learn what works.

**Do not start until** a hook has won for free, the page works, and a test signup recorded its ID.

1. **Set your target cost per signup.** It must be low enough that customers still earn you money. Your own numbers decide this, not Claude.
2. **Work out the test budget:** `target × 3 × number of ads`. With a $60 target and 5 ads, that is $60 × 3 × 5 = **$900**.
3. Set a spending limit inside the ad platform. Upload ads **paused**, check them, then switch them on yourself.
4. Export the results as `ads.csv`, using totals since each ad started:

   ```
   ad_name,spend,signups
   DB001_deciding_video_v1,900,20
   DB001_deciding_image_v1,200,0
   DB002_waste_video_v1,120,1
   DB002_waste_image_v1,400,3
   DB003_kids_video_v1,300,4
   ```

5. Run the rules:

   ```bash
   python3 skills/ad-budget-rules/scripts/ad_rules.py ads.csv --target 60
   ```

   | Ad | Cost per signup | Answer | Why |
   |---|---|---|---|
   | DB001 video | $45 | ASK FOR BUDGET | 10 or more signups, below target |
   | DB002 image | $133 | PAUSE | More than twice the target |
   | DB003 video | $75 | KEEP | No rule fired; look again later |
   | DB001 image | none | PAUSE | Spent three times the target with no signups |
   | DB002 video | $120 | WAIT | Not enough spent to judge |

The script only advises. You make the change in the ad platform. Before pausing an ad with no signups, check that tracking was working.

**Done when:** every ad has an answer, and you have acted on it.

---

## Part 6: Keep customers and decide (80 to 100)

### Step 15. Keep the customers you won

**Goal:** people stay after the first purchase. A cheap signup that leaves is a loss.

> Use lifecycle-retention. Here are our support tickets and cancel reasons: [file path]

Remove personal details from the files first.

1. Define **activation**, the first moment a customer gets what they came for. For DinnerBox: "cooked the first meal", not "created an account".
2. Fix the most common problem in the product first. Email is second best.
3. Approve emails that react to behaviour. Each one needs a trigger, a stop rule and someone to answer replies.
4. Record every cancel reason next to the customer's first idea ID.

**Done when:** the first emails are live and cancel reasons are being recorded.

### Step 16. Get found

**Goal:** people find you without ads. This is slow, so start it alongside step 14.

**On Google.** Export 90 days of queries and pages from Google Search Console, then type:

> Use search-pages on this export and find the pages that almost rank.

**In AI assistants.** Type:

> Use ai-visibility-tracker to write 50 questions a buyer would ask.

Ask the assistants those questions each week, record the answers in `answers.csv`, then run:

```bash
python3 skills/ai-visibility-tracker/scripts/summarise.py answers.csv
```

Fifty questions is a lot by hand. Start with ten if you need to, but keep the same ones each week. Compare at least four weeks before drawing conclusions.

**Done when:** you have improved your first almost-ranking page and logged your first week of answers.

### Step 17. Decide: keep, change or stop

**Goal:** turn results into a decision.

> Use marketing-review. Here are our spend, customers and margin by idea: [file path]

**Payback** is the main number:

```
payback = margin from new customers in their first 60 days ÷ what you spent to win them
```

Margin is what remains after the cost of delivering the product, not total sales. Above 1.0 means the money came back.

| Idea | Spend | New customers | 60-day margin | Payback | Decision |
|---|---|---|---|---|---|
| DB001 | $1,100 | 20 | $1,540 | 1.4 | Keep |
| DB002 | $520 | 4 | $210 | 0.4 | Stop |

Review twice:

- **Day 14:** look at early signs only, such as hooks, signups and activation. It is too soon for payback.
- **After customers have been with you for 60 days:** judge payback.

With only a few customers, treat results as a hint, not proof.

Then close the loop:

- **Keep:** ask for more budget, a little at a time.
- **Change:** change one thing and test again.
- **Stop:** write what happened in `marketing-brain/failed.md`, then go back to step 8 for the next angle.

**Done when:** each idea has a decision and the next test is chosen. **That is 100: one full loop, from customer words to a decision based on money.**

---

## Your weekly routine after that

| When | Do this |
|---|---|
| Daily | Check social listening and answer replies |
| Monday | Run the ad rules; log AI assistant answers |
| Midweek | Approve new drafts and publish |
| Friday | Record hooks and cancel reasons |
| Monthly | Run `marketing-review`; check that old pages are still true; update `marketing-brain` |

Run one or two ideas at a time. More than that makes results hard to read.

---

## If something goes wrong

| Problem | Fix |
|---|---|
| Claude does not know the skills | Repeat step 1, number 3, and start a new session |
| Claude picks the wrong skill | Name it: "Use customer-research to..." |
| The writing sounds generic | Add real examples to `voice.md` and `customers.md` |
| `MONID_API_KEY is empty` | Add the key to `.env` and save the file |
| `no .env found` | Run the command from the `ai_marketing` folder |
| `Monid answered 401` | The key is wrong or expired; create a new one |
| `Monid answered 402` | Your Monid balance is too low |
| Monid says the maximum cost was exceeded | Ask for fewer results, or raise the limit in `.env` yourself |
| A quote fails the check | It is not word for word; fix it or drop it |
| Ads show no signups | Test the tracking before blaming the ad |
| Many customers show as `unknown` | IDs are being lost; check links and the hidden form field |
| `python3: command not found` | Install Python from [python.org](https://www.python.org/downloads/) |

---

## Words used here

| Word | Meaning |
|---|---|
| Skill | Written instructions that teach Claude one job |
| Angle | One reason to buy, for one kind of person |
| Hook | The first line of a post, or first two seconds of a video |
| Idea ID | A short code, such as `DB001`, that follows an idea everywhere |
| Landing page | The page people reach after clicking your ad, post or email |
| Activation | The first moment a customer gets what they came for |
| Margin | What is left from a sale after the cost of delivering it |
| Payback | 60-day margin divided by the money spent to win those customers |
| API key | A password that lets a program use your account |

---

**Start now:** do step 1, then type *"Create a marketing brain for my company. Interview me, one file at a time."*
