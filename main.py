from pathlib import Path

EXCUSE_LINE = "I flagged your 10:30 invite as phishing, and Security sent me a $25 Starbucks card for catching you."


def write_entry(text: str) -> None:
    payload = text + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    write_entry(EXCUSE_LINE)
    print(EXCUSE_LINE)


if __name__ == "__main__":
    main()
