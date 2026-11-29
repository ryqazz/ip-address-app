"""CSV export for IP Address Information Tool results."""
import csv
import json
from datetime import datetime


def save_csv(data, filename=None):
    """Save a result dictionary to a timestamped CSV file (header row + one data row).

    Returns the file name. Nested values (lists/dicts) are written as JSON text.
    """
    filename = filename or f"ip_report_{datetime.now():%Y%m%d_%H%M%S}.csv"
    row = {key: json.dumps(value) if isinstance(value, (list, dict)) else value
           for key, value in data.items()}
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row))
        writer.writeheader()
        writer.writerow(row)
    return filename
