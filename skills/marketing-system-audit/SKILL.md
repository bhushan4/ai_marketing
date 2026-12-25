---
name: marketing-system-audit
description: Map a company's marketing stack onto five layers (data, brain, agents, channels, measurement), find the weakest one, and decide how much autonomy each agent gets. Use when someone asks where to start with AI marketing, why their marketing agents give bad output, or what to build next.
---

# Marketing system audit

Find out whether the company has a system or a pile of disconnected tools, then name the one thing to build next.

## Inputs

Ask for, or look up, the tools in use today, who runs each one, and which recurring marketing jobs already involve an agent. If a `marketing-brain/` folder exists, read it first.

## Steps

1. **Fill in the five layers.** List what exists today in each, bottom up. Write "empty" where there is nothing.

   | Layer | Holds | Sign it is working |
   |---|---|---|
   | 1. Data | Spend, signups, revenue and product events in one database | One query answers a question that spans two tools |
   | 2. Brain | Short text files on customers, offers, voice and past failures | A new hire could write a decent email from them |
   | 3. Agents | Scheduled jobs that read, draft or act | They run without someone pasting context in |
   | 4. Channels | Site, search, email, ads, social, partners | Each reports results under a shared idea ID |
   | 5. Measure | What worked and what to do next | Someone makes a decision from it on a fixed day |

2. **Diagnose downward.** For each complaint about an agent, check the layer below it before touching the prompt. Generic copy usually means a thin brain. Wrong numbers usually mean the agent is joining live tools itself instead of reading one database.

3. **Check the read and write paths.** Agents should read from the shared database, refreshed on a schedule, and call a channel tool only to send or change something. Flag any agent that queries several tools live and reconciles customers on its own.

4. **Classify every agent by the harm it can do.**

   | Type | Examples | Autonomy |
   |---|---|---|
   | Reader | Summarises calls, reviews, tickets, rankings | Runs unattended |
   | Maker | Drafts pages, posts, ads, emails | A person reviews every output before it ships |
   | Mover | Sends, publishes, pauses, spends | Narrow credentials and hard caps enforced outside the prompt |

   For each mover, name the control that would stop it if it ignored its instructions: a read-only key, a spend cap on the account, an allow-list. An instruction in a prompt does not count.

5. **Pick one next step.** Choose the lowest layer that is empty or broken. If everything is empty, the starting kit is one coding agent, one database, the existing analytics tool and one channel already in use.

## Output

- The filled-in five-layer table
- The agent table, with type and the control that limits each mover
- One recommended next build, why it comes first, and which skill in this set covers it
- Anything you could not verify, marked as such

## Rules

- Do not recommend new tools for upper layers while a lower one is empty.
- Do not guess what is in a tool you have not seen. Ask.
