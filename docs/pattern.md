# Pattern note: check limits per category

## Why limits are checked per category

Spending decisions are made per category, not in aggregate. A person chooses a grocery run, a meal out, or a trip, and each choice draws on a different part of a budget. A single total across all categories can stay under a single total limit while one category quietly passes the limit set for it, and the person learns nothing they can act on. Totalling per category keeps the signal at the level where a choice can still change.

Naming the status of each category matters as well. A report that only flags categories already over a limit misses the moment when a warning is most useful, which is while spending is near the limit and the next purchase is still a choice. Reporting within, near, and over gives that earlier signal a name.

## Why a rejected transaction is never totalled

A transaction with no identifier cannot be told apart from a repeat of itself, and a transaction in a category with no limit cannot be judged at all. Totalling either one would put a number into a category total that nobody can trace or defend. Holding rejected transactions out of every total keeps each total explainable, item by item.

## Why the limits live in one place

When limits are scattered, two parts of a system can judge the same category against different limits, and neither part is clearly wrong. Holding one limit per category in one place gives the whole system a single definition of near and over, and changing a limit becomes one deliberate edit that can be reviewed.

## What the demo models

1. A limit table holding one monthly limit for each of three categories.
2. Intake checks for identifier, duplicate, description, category, and amount.
3. A total per category built only from accepted transactions.
4. A status per category of within, near, or over, based on its share of its limit.

## What the demo does not model

1. Live data. The demo reads no account and no transaction feed.
2. Limit setting. The demo takes its limits as given and never asks who set them.
3. Alert delivery. The demo prints its report and sends nothing to anyone.
4. Financial advice. The demo reports totals against limits and recommends nothing.

## Grounding

The pattern connects to Vane, a fintech card recommendation concept in development by Nirmeet Rao and presented on his portfolio at nirmeetrao.com. Vane works with spending by category, as the earlier spend categorization pattern in this series also shows. No metrics, users, or outcomes are claimed for that concept here. The transactions, amounts, and limits in the demo are invented for illustration, and nothing in this repository is financial advice.
