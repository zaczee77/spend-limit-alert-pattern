# Demo: spend limit alert

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every transaction in it is invented for illustration, and it is not financial advice.

## How to run it

Run this command from the demo folder:

    python3 alert_demo.py

## What it does

1. It receives 11 invented transactions, each with an identifier, a category, a description, and an amount, plus a limit table holding one monthly limit for groceries, dining, and travel.
2. Intake rejects a duplicate item, a missing identifier, a missing description, an unknown category, and an invalid amount, which leaves 6 accepted transactions.
3. It totals the accepted spending per category and compares each total with the limit for that category.
4. It reports groceries as near its limit at 450 of 500, dining as over its limit at 240 of 200, and travel as within its limit at 500 of 800.
5. No alert is sent to anyone by this demo. The report is printed only.

## Expected result

Six transactions are accepted and five are rejected, one for each named reason. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Vane product. It holds no real account, reads no live transaction feed, and gives no financial advice. It totals invented spending against invented limits, and it never judges whether a limit is right for any person.
