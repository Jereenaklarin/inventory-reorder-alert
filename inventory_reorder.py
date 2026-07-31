import csv
import os
from datetime import date

INPUT_FILE = "inventory.csv"
OUTPUT_FILE = "restock_report.csv"
HEALTHY_MULTIPLIER = 2  # reorder up to 2x the threshold


def load_inventory(filepath):
    """Read CSV into a list of dicts, skipping malformed rows."""
    inventory = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=2):  # row 1 is header
            try:
                item = {
                    "item_name": row["item_name"].strip(),
                    "quantity": int(row["quantity"]),
                    "threshold": int(row["threshold"]),
                }
                inventory.append(item)
            except (KeyError, ValueError) as e:
                print(f"  [Warning] Skipping row {i} — {e}")
    return inventory


def classify_item(item):
    """Return 'OK', 'Low', or 'Critical' based on stock vs threshold."""
    qty = item["quantity"]
    threshold = item["threshold"]
    if qty <= 0:
        return "Critical"
    elif qty < threshold * 0.25:
        return "Critical"
    elif qty < threshold:
        return "Low"
    else:
        return "OK"


def reorder_quantity(item):
    """How many units to order to reach a healthy level."""
    target = item["threshold"] * HEALTHY_MULTIPLIER
    shortfall = target - item["quantity"]
    return max(0, shortfall)


def generate_report(inventory):
    """Print a console report and write flagged items to CSV."""
    flagged = []

    print("\n" + "=" * 60)
    print(f"  INVENTORY REORDER ALERT SYSTEM — {date.today()}")
    print("=" * 60)

    for item in inventory:
        status = classify_item(item)
        reorder_qty = reorder_quantity(item) if status != "OK" else 0
        item["status"] = status
        item["reorder_qty"] = reorder_qty

        symbol = "✅" if status == "OK" else ("🔴" if status == "Critical" else "🟡")
        print(f"  {symbol}  {item['item_name']:<30} Qty: {item['quantity']:<6} "
              f"Threshold: {item['threshold']:<6} Status: {status}")

        if status != "OK":
            flagged.append(item)

    print("=" * 60)
    print(f"\n  {len(flagged)} item(s) need restocking out of {len(inventory)} total.\n")

    # --- Simulated email alert ---
    if flagged:
        print("-" * 60)
        print("  📧 SIMULATED EMAIL ALERT")
        print("-" * 60)
        print(f"  Subject: [RESTOCK ALERT] {len(flagged)} items need attention — {date.today()}")
        print()
        print("  Dear Warehouse Team,")
        print()
        print("  The following items are running low and require a reorder:\n")
        for item in flagged:
            print(f"    • {item['item_name']} — Status: {item['status']}, "
                  f"Current Qty: {item['quantity']}, "
                  f"Suggested Reorder: {item['reorder_qty']} units")
        print()
        print("  Please action this at your earliest convenience.")
        print("  — Automated Inventory System")
        print("-" * 60)

    # --- Export to CSV ---
    if flagged:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["item_name", "quantity", "threshold", "status", "reorder_qty"])
            writer.writeheader()
            writer.writerows(flagged)
        print(f"\n  📁 Report saved to: {OUTPUT_FILE}\n")


def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: '{INPUT_FILE}' not found. Please place your CSV in the same folder.")
        return

    print(f"\n  Loading inventory from '{INPUT_FILE}'...")
    inventory = load_inventory(INPUT_FILE)

    if not inventory:
        print("  No valid inventory data found.")
        return

    generate_report(inventory)

    # --- Reflection note ---
    print("  💡 REFLECTION: With more time, I would add:")
    print("     1. A scheduled daily run (e.g. via cron or APScheduler)")
    print("     2. Real email delivery using smtplib or SendGrid")
    print("     3. Historical trend tracking to predict future stockouts")
    print("     4. Supplier API integration to auto-generate purchase orders")
    print("     5. A simple dashboard (Streamlit) for non-technical managers\n")


if __name__ == "__main__":
    main()