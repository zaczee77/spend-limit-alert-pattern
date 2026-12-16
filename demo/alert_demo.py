"""Spend limit alert reference demo.

Plain Python, no external packages, no network calls.
Every transaction below is invented for illustration.
This holds no real account and gives no financial advice.
"""

LIMITS = {
    "groceries": 500,
    "dining": 200,
    "travel": 800,
}

SAMPLE_TRANSACTIONS = [
    {"id": "txn 1", "category": "groceries", "description": "Weekly market run", "amount": 240},
    {"id": "txn 2", "category": "groceries", "description": "Pantry restock", "amount": 210},
    {"id": "txn 3", "category": "dining", "description": "Team lunch", "amount": 130},
    {"id": "txn 4", "category": "dining", "description": "Family dinner out", "amount": 110},
    {"id": "txn 5", "category": "travel", "description": "Train tickets", "amount": 300},
    {"id": "txn 6", "category": "travel", "description": "Hotel deposit", "amount": 200},
    {"id": "txn 3", "category": "dining", "description": "Team lunch repeated", "amount": 130},
    {"id": "", "category": "groceries", "description": "A transaction with no identifier", "amount": 50},
    {"id": "txn 7", "category": "groceries", "description": "", "amount": 40},
    {"id": "txn 8", "category": "entertainment", "description": "Concert tickets", "amount": 90},
    {"id": "txn 9", "category": "dining", "description": "A transaction with no amount", "amount": 0},
]


def check_transactions(transactions):
    accepted = []
    rejections = []
    seen_ids = set()
    totals = {category: 0 for category in LIMITS}

    for item in transactions:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        if not item.get("description", ""):
            rejections.append("missing description")
            continue
        if item.get("category", "") not in LIMITS:
            rejections.append("unknown category")
            continue
        if not item.get("amount", 0) or item.get("amount", 0) <= 0:
            rejections.append("invalid amount")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        totals[item["category"]] += item["amount"]

    statuses = {}
    for category, total in totals.items():
        share = total / LIMITS[category]
        if total > LIMITS[category]:
            statuses[category] = "over"
        elif share >= 0.8:
            statuses[category] = "near"
        else:
            statuses[category] = "within"

    return {
        "received": len(transactions),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "totals": totals,
        "statuses": statuses,
    }


def main():
    result = check_transactions(SAMPLE_TRANSACTIONS)

    print("Spend limit alert reference demo")
    print("All sample transactions are invented.")
    print(f"Transactions received: {result['received']}")
    print(f"Transactions accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for category in sorted(result["totals"]):
        print(f"{category}: total {result['totals'][category]} of limit {LIMITS[category]}, status {result['statuses'][category]}")

    assert result["received"] == 11
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "invalid amount",
        "missing description",
        "missing identifier",
        "unknown category",
    ]
    assert result["totals"] == {"groceries": 450, "dining": 240, "travel": 500}
    assert result["statuses"] == {"groceries": "near", "dining": "over", "travel": "within"}

    print("All checks passed.")


if __name__ == "__main__":
    main()
