#!/usr/bin/env python3
import sys

# Define the allowed ranges for each cron field
FIELDS = [
    ("minute", 0, 59),
    ("hour", 0, 23),
    ("day of month", 1, 31),
    ("month", 1, 12),
    ("day of week", 0, 6)
]

def expand_field(field_str, min_val, max_val):
    """
    Expands a single cron field string (like '*/15', '1-5', '1,15', or '*')
    into a list of integer values.
    """
    values = set()

    # Split comma-separated parts (e.g., "1,15" or "*/15,10-20")
    for part in field_str.split(","):
        part = part.strip()
        if part == "*":
            # All values in range
            values.update(range(min_val, max_val + 1))
        elif part.startswith("*/"):
            # Step values (e.g., */15)
            step = int(part[2:])
            values.update(range(min_val, max_val + 1, step))
        elif "-" in part:
            # Range (e.g., 1-5)
            start, end = map(int, part.split("-"))
            values.update(range(start, end + 1))
        else:
            # Single number
            values.add(int(part))

    return sorted(values)

def main():
    if len(sys.argv) != 2:
        print("Usage: python cron_parser.py '<cron_string>'")
        sys.exit(1)

    cron_str = sys.argv[1].strip()
    parts = cron_str.split()

    if len(parts) < 6:
        print("Error: expected 6 fields (5 time fields + command).")
        sys.exit(1)

    # Separate the time fields from the command
    time_fields = parts[:5]
    command = " ".join(parts[5:])

    # Expand and print
    for (name, min_val, max_val), field_str in zip(FIELDS, time_fields):
        expanded = expand_field(field_str, min_val, max_val)
        print(f"{name.ljust(14)}{' '.join(map(str, expanded))}")
    print(f"{'command'.ljust(14)}{command}")

if __name__ == "__main__":
    main()
