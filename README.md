# Spend limit alert pattern

A pattern note and a small runnable reference demo for comparing spending in each category against a limit set for that category, and for naming the categories that need attention before the limit is passed. The pattern connects to Vane, a fintech card recommendation concept in development by Nirmeet Rao and presented on his portfolio. Vane works with spending by category, and this repository shows one small mechanism that supports that kind of product, which is a limit check that totals accepted spending per category and reports each category as within, near, or over its limit.

## The problem

A cardholder learns about overspending most clearly after the fact, when a statement arrives and the money is already spent. A total across all categories hides the detail that matters, because one category can pass its limit while the overall total still looks ordinary. Advice built on that total arrives late and points nowhere specific.

The fix is to total spending category by category, compare each total against the limit set for that category, and name the categories that are near or over. A category near its limit is a prompt to look while there is still time to act. A category over its limit is named plainly, with its total and its limit side by side.

## What the pattern requires

1. Every transaction carries an identifier, a category, a description, and a positive amount.
2. Intake rejects a transaction with no identifier as a missing identifier, a repeated identifier as a duplicate item, a transaction with no description as a missing description, a transaction in a category with no limit as an unknown category, and a transaction with no positive amount as an invalid amount.
3. The limit for each category is held in one place, so every total is judged against the same set of limits.
4. Only accepted transactions are totalled, and each category is reported as within, near, or over based on its share of its limit.
5. A rejected transaction is never totalled. It goes back with its reason named.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 11 invented transactions into the check. Six transactions are accepted, five are rejected for five named reasons, and the accepted spending is reported as groceries near its limit, dining over its limit, and travel within its limit. All of its built in checks pass.

The docs folder holds the pattern note: why limits are checked per category, why each rejection names its reason, and what the demo does and does not model.

## What this is not

This demo is not the Vane product, it holds no real account, and it gives no financial advice. It works on invented transactions in memory only, reads no file from disk, and claims nothing about real spending. A real product would add the steps this demo does not model, such as reading live transactions, setting limits with the cardholder, and sending alerts as spending happens. None of those are modeled here.

## Links

1. Vane card recommendation case study: https://github.com/zaczee77/vane-card-recommendation
2. Spend categorization pattern: https://github.com/zaczee77/spend-categorization-pattern
3. Portfolio: https://nirmeetrao.com
4. GitHub: https://github.com/Zaczee77
5. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
