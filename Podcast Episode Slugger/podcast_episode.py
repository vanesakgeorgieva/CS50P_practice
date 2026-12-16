def main():
    raw = input("Title: ")
    print(make_slug(raw))


def make_slug(text: str) -> str:
    formatted = text.strip().upper().split()
    body = "-".join(formatted)[:12]
    if not body:
        return ""
    return "ep-" + body


if __name__ == "__main__":
    main()

'''
User-entered titles often contain inconsistent capitalization and messy spacing.
Build a clean string normalizer that produces compact, standardized identifiers with a strict 12-character body limit.
• SPECIFICATION
• Implement make_slug(text: str) → str.
• Strip leading/trailing whitespace and collapse any consecutive internal whitespace into a single "-".
• Convert all letters to UPPERCASE.
• Truncate the normalized body (before adding the prefix) to at most 12 characters.
• Prepend "ep-" to the result. If the input is empty or whitespace-only, return It (without the prefix).
'''