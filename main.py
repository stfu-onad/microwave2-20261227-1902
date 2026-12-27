"""A sign for the office microwave, polite to a fault."""

from pathlib import Path

GREETING = "Dear colleagues,"
WARNING = "fish reheated here will attend every meeting until Friday,"
REQUEST = "so please, with love, choose the soup."
SIGN_OFF = "Thank you for understanding."


def sign_text() -> str:
    """Tape-ready: one courteous rule, signed with gratitude."""
    parts = [GREETING, WARNING, REQUEST, SIGN_OFF]
    return " ".join(part.strip() for part in parts)


def main() -> None:
    text = sign_text()
    if len(text) > 160 or not text.strip():
        raise SystemExit(f"sign breaks the 160-character gate: {len(text)}")
    target = Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
