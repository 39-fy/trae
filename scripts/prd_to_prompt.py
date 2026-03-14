#!/usr/bin/env python3
"""
PRD to AI Prompt Converter
Converts a PRD into a ready-to-use prompt for AI coding tools.
"""

import sys
from pathlib import Path

def prd_to_prompt(prd_path):
    """Convert PRD to AI prompt."""
    with open(prd_path, 'r') as f:
        content = f.read()

    prompt = f"""You are an expert full-stack developer specializing in rapid prototyping with AI tools.

Please implement the following PRD as a working prototype. Focus on getting a functional MVP that demonstrates core functionality.

---

{content}

---

## Implementation Guidelines

1. **Start with the most critical user path**: Make sure the core value proposition works first
2. **Use modern, maintainable technologies**: Choose frameworks that are well-supported
3. **Keep it simple**: Don't over-engineer - this is a prototype
4. **Focus on UX**: Make it pleasant to use even if features are limited
5. **Document your choices**: Leave comments explaining key decisions

## Priority Order

1. Get the core features working end-to-end
2. Add basic styling (doesn't need to be perfect)
3. Handle edge cases (basic error handling is fine)
4. Polish and refine

Let me know if any part of the PRD is unclear and I'll provide more details.
"""
    return prompt

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python prd_to_prompt.py <prd-file>")
        sys.exit(1)

    prd_path = Path(sys.argv[1])
    if not prd_path.exists():
        print(f"Error: File not found: {prd_path}")
        sys.exit(1)

    prompt = prd_to_prompt(prd_path)
    print(prompt)
