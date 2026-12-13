from pathlib import Path

ENTRY = (
    "One star: he reloads after every death and calls it a no-hit run. "
    "I have died 312 times, Kevin. The run has hits. I am the hits."
)


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    validate_entry(ENTRY)
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
