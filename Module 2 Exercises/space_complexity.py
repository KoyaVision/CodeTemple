"""Coding Temple | Space Complexity Practice Exercise

Run the example with both methods:
    python3 space_complexity.py

Run one method on a CSV file with an email column:
    python3 space_complexity.py contacts.csv --method sort
    python3 space_complexity.py contacts.csv --method set
"""

import argparse
import csv


# Part 1 - Classify space complexity
# Count the space used by the result, excluding the original input.

# A. O(n) because reversing the string creates a copy of all n characters.
def reverse_string(s):
    return s[::-1]


# B. O(k) because the dictionary stores one entry per distinct character,
# which is O(n) in the worst case when all n characters are different.
def count_letters(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts


# C. O(n²) because the matrix stores n rows with n values in each row.
def matrix_identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


# D. O(1) because the loop reuses one running total and the current number.
def running_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    print(total)


# Part 2 - Find duplicate email addresses in a CSV with 5 million rows

# Approach 1 - Set
# Time: O(n) on average. Space: O(n) in the worst case.
def find_duplicates_set(emails):
    seen = set()
    duplicates = set()

    for email in emails:
        if email in seen:
            duplicates.add(email)
        else:
            seen.add(email)

    return duplicates


# Approach 2 - Sort and scan
# Time: O(n log n) for sorting plus O(n) for the scan. Space: O(n).
def find_duplicates_sort(emails):
    ordered = sorted(emails)
    duplicates = set()

    # Sorting puts equal addresses next to each other.
    for i in range(1, len(ordered)):
        if ordered[i] == ordered[i - 1]:
            duplicates.add(ordered[i])

    return duplicates


# My decision
#
# 4 GB of RAM: I would choose sort and scan to reduce the risk of running
# out of memory. A list usually uses less memory per entry than a set.
# I would still check that the list, sorting workspace and results fit.
#
# 64 GB of RAM: I would choose the set approach to prioritize speed.
# With enough memory, I can check each address as I read it and avoid
# sorting all 5 million entries.
#
# Both methods use O(n) space in the worst case. Both return each repeated
# address once, even if it appears three or more times.


def read_emails(filename):
    """Read one address at a time, skipping blanks and preserving case."""
    with open(filename, newline="", encoding="utf-8-sig") as file:
        rows = csv.reader(file)
        headers = [name.strip().lower() for name in next(rows, [])]
        if "email" not in headers:
            raise ValueError("The CSV needs a column named email.")
        column = headers.index("email")

        for row in rows:
            if len(row) > column:
                email = row[column].strip()
                if email:
                    yield email


def main():
    parser = argparse.ArgumentParser(description="Find repeated email addresses.")
    parser.add_argument("filename", nargs="?", help="CSV file with an email column")
    parser.add_argument("--method", choices=["set", "sort"], default="set")
    args = parser.parse_args()

    if not args.filename:
        sample = [
            "ada@example.com", "sam@example.com", "ada@example.com",
            "lee@example.com", "sam@example.com", "ada@example.com",
        ]
        print("Set:", sorted(find_duplicates_set(sample)))
        print("Sort and scan:", sorted(find_duplicates_sort(sample)))
        return

    try:
        emails = read_emails(args.filename)
        if args.method == "sort":
            duplicates = find_duplicates_sort(emails)
        else:
            duplicates = find_duplicates_set(emails)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    print(f"Distinct addresses that appeared more than once: {len(duplicates)}")
    for email in duplicates:
        print(email)


if __name__ == "__main__":
    main()
