#!/usr/bin/env python3
"""
Category TSV Parser
Parses category TSV files and extracts Level 2 sub-categories.
"""

import csv
import sys
from pathlib import Path
from typing import List, Dict, Optional


def parse_tsv(filepath: str) -> List[Dict]:
    """
    Parse a category TSV file and return list of category dictionaries.

    Args:
        filepath: Path to the TSV file

    Returns:
        List of dictionaries with category data
    """
    categories = []

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter='\t')
            for row in reader:
                categories.append({
                    'id': row.get('Id', '').strip(),
                    'level': row.get('Level', '').strip(),
                    'pid': row.get('Pid', '').strip(),
                    'name': row.get('Name', '').strip().strip("'"),
                    'url': row.get('Url', '').strip(),
                    'sort': int(row.get('Sort', 0)) if row.get('Sort', '').strip().isdigit() else 0,
                    'num': row.get('Num', '').strip(),
                    'status': row.get('Status', '').strip(),
                })
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"Error parsing TSV: {e}")
        sys.exit(1)

    return categories


def filter_level2(categories: List[Dict]) -> List[Dict]:
    """
    Filter to only Level 2 categories (sub-categories).

    Args:
        categories: List of all category dictionaries

    Returns:
        Filtered list of Level 2 categories only
    """
    return [c for c in categories if c['level'] == '2']


def sort_by_priority(categories: List[Dict]) -> List[Dict]:
    """
    Sort categories by Sort value (descending - highest priority first).

    Args:
        categories: List of category dictionaries

    Returns:
        Sorted list
    """
    return sorted(categories, key=lambda x: x['sort'], reverse=True)


def build_url(base: str, slug: str) -> str:
    """
    Build full URL from slug.

    Args:
        base: Base domain (e.g., https://www.callie.com)
        slug: URL slug (e.g., mothers-day-necklace)

    Returns:
        Full URL with tracking parameter
    """
    return f"{base.rstrip('/')}/{slug}"


def main():
    if len(sys.argv) < 2:
        print("Usage: parse_category.py <category.tsv>")
        sys.exit(1)

    filepath = sys.argv[1]
    categories = parse_tsv(filepath)
    level2 = filter_level2(categories)
    sorted_cats = sort_by_priority(level2)

    print(f"Found {len(sorted_cats)} Level 2 categories:\n")
    for cat in sorted_cats[:10]:
        print(f"  [{cat['sort']:5d}] {cat['name']} -> {cat['url']}")

    if len(sorted_cats) > 10:
        print(f"  ... and {len(sorted_cats) - 10} more")


if __name__ == '__main__':
    main()
