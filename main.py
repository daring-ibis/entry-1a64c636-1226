import os
from pathlib import Path

ENTRY_TEXT = (
    "Pressure-cook pork bones, chicken feet, 1L water 45 min, fry 2 tbsp white "
    "miso in oil until amber, ladle hot broth into miso, add 1 tbsp soy, boil "
    "fresh noodles 2 min, top with chashu, egg, scallions."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
