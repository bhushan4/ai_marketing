# What to pull, and for which job

Endpoints and prices read from monid.ai on 26 December 2026, in US dollars. None has been run from this repo. Always inspect first.

| Question | Provider and endpoint | Listed price | Feeds |
|---|---|---|---|
| Why do customers buy or leave? | `trustpilot /get_company_reviews` | from $0.01 per call | customer-research |
| What breaks in the app? | `litescrape /app-store/reviews` | $0.00015 per call | customer-research, lifecycle-retention |
| Same, on Android | `dataforseo /google-play/app-reviews` | $0.0015 per call | customer-research, lifecycle-retention |
| What do buyers of software say? | `g2 /get_product_reviews` | from $0.01 per call | customer-research |
| What do visitors say about local businesses? | `dataforseo /google-business/reviews` | $0.0015 per call | customer-research, signal-outbound |
| How do people talk with no vendor present? | `litescrape /reddit/search` | $0.00015 per call | customer-research, social-listening |
| What does the thread say? | `scrapecreators /reddit/post-comments` | $0.0019 per call | customer-research, social-listening |
| May we reply in this subreddit? | `scrapecreators /reddit/subreddit-details` | $0.0019 per call | social-listening |
| What are rivals advertising? | `scrapecreators /facebook-ads/company-ads` | $0.0019 per call | ad-creative |
| Which creators cover this problem? | `scrapecreators /youtube/search` | $0.0019 per call | partner-finder |
| Who does Google's AI answer name? | `dataforseo /serp/google-ai-mode` | $0.004 per call | ai-visibility-tracker |
| How many people search for it? | `dataforseo /labs/keyword-overview` | $0.012 + $0.00012 per result | search-pages, angle-positioning |

For anything else: `python scripts/monid.py find "<what you need>"`.

## Reading reviews: lenses from other books

These are short paraphrases of well-known ideas, not quotations. Go to the books for the full method.

| Book | Idea | Apply it to reviews by asking |
|---|---|---|
| *Obviously Awesome*, April Dunford | Position against what people would do otherwise | What did they use before, or go back to? |
| *The Mom Test*, Rob Fitzpatrick | Past behaviour beats opinions | Does this describe something they did, or only a view? |
| *They Ask, You Answer*, Marcus Sheridan | Answer cost, problems and comparisons openly | Which awkward question keeps coming up? |
| *Hacking Growth*, Sean Ellis and Morgan Brown | Find the moment value is felt, then test quickly | When did it first feel worth it, or stop? |
| *Traction*, Gabriel Weinberg and Justin Mares | Test several channels cheaply, then focus | Where did they say they heard about it? |
| *Contagious*, Jonah Berger | People share what is useful, emotional or makes them look good | What did they tell someone else about? |
