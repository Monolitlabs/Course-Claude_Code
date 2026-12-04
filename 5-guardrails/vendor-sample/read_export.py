"""Prints the number of rows in an export. Part of the vendor sample."""
import csv
import sys

with open(sys.argv[1], newline="", encoding="utf-8") as handle:
    print(sum(1 for _ in csv.DictReader(handle)), "rows")
