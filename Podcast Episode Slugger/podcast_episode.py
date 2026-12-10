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