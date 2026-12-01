#!/usr/bin/env python3
"""Dinner Table Argument Line — one-line entry writer.

Writes the final unpopular-food-opinion line to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = "Thanksgiving is perfect \u2014 the turkey is the worst part of it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
