# Inventory Reorder Alert System

A Python automation script that scans warehouse stock data, flags low inventory, and generates a restock report.

## Features
- Reads stock data from a CSV file
- Classifies items as OK / Low / Critical
- Suggests reorder quantities
- Simulates an email alert for flagged items
- Exports flagged items to `restock_report.csv`
- Handles malformed/missing data without crashing

## How to Run
1. Place `inventory.csv` and `inventory_reorder.py` in the same folder
2. Run: `python inventory_reorder.py`
3. Check console output + generated `restock_report.csv`

## Tech Stack
Python 3 · csv · datetime · os

## Author
Your Name — Python Intern Assessment, Fobes Skill Itech Pvt Ltd
