#!/usr/bin/env python3
"""
PRD Completeness Checker
Checks if a PRD has all required sections and provides feedback.
"""

import sys
import re
from pathlib import Path

REQUIRED_SECTIONS = [
    "Target Users",
    "Problem Statement",
    "Core Features",
    "NOT Doing",
    "Tech Stack"
]

def check_prd(prd_path):
    """Check PRD for completeness."""
    with open(prd_path, 'r') as f:
        content = f.read()

    results = {
        'present': [],
        'missing': [],
        'issues': []
    }

    # Check for required sections
    for section in REQUIRED_SECTIONS:
        # Look for section headers (### or ##)
        patterns = [f"### {section}", f"## {section}", section]
        found = any(re.search(pattern, content, re.IGNORECASE) for pattern in patterns)
        if found:
            results['present'].append(section)
        else:
            results['missing'].append(section)

    # Check for vague language
    vague_patterns = [
        (r'\busers?\b', "'users' - be more specific about who"),
        (r'\beasy\b', "'easy' - define what 'easy' means"),
        (r'\bsimple\b', "'simple' - what does simple look like?"),
        (r'\bquickly\b', "'quickly' - specify expected time"),
    ]

    for pattern, message in vague_patterns:
        if re.search(pattern, content, re.IGNORECASE):
            results['issues'].append(message)

    return results

def print_results(results):
    """Print check results."""
    print("=== PRD Completeness Check ===\n")

    if results['present']:
        print("✅ Sections Present:")
        for section in results['present']:
            print(f"  - {section}")
        print()

    if results['missing']:
        print("❌ Sections Missing:")
        for section in results['missing']:
            print(f"  - {section}")
        print()

    if results['issues']:
        print("⚠️  Areas to Improve:")
        for issue in results['issues']:
            print(f"  - {issue}")
        print()

    if not results['missing'] and not results['issues']:
        print("✅ PRD is complete and clear!")
    elif len(results['missing']) == 0:
        print("⚠️  All sections present, but consider improvements above.")
    else:
        print("❌ PRD is incomplete. Please add missing sections.")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python check_prd.py <prd-file>")
        sys.exit(1)

    prd_path = Path(sys.argv[1])
    if not prd_path.exists():
        print(f"Error: File not found: {prd_path}")
        sys.exit(1)

    results = check_prd(prd_path)
    print_results(results)

    # Exit with error if sections are missing
    sys.exit(0 if not results['missing'] else 1)
