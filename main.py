"""Write the office microwave rule for make.fun."""

from pathlib import Path


LINE = 'Kindly cover your soup, dear colleague: the microwave is a shared appliance, not a Jackson Pollock retrospective.'
ENTRY_PATH = Path("/output/entry.txt")


def encode_entry(line: str) -> bytes:
    """Encode the rule as UTF-8 with a single trailing line feed."""
    return line.encode("utf-8") + b"\n"


def write_entry(destination: Path, content: bytes) -> None:
    """Create the output directory and replace any previous entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)

    # Binary writes preserve the line feed on every platform.
    destination.write_bytes(content)


def main() -> None:
    """Publish the fixed rule without reading input or printing it."""
    content = encode_entry(LINE)
    write_entry(ENTRY_PATH, content)


if __name__ == "__main__":
    main()
