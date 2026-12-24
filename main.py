"""Write the five-minute high-protein bowl recipe to the output directory."""

import os
from pathlib import Path

LINE = (
    "90-second tuna melt bowl: 120g drained tuna (28g protein) + 40g "
    "cheddar (10g), 1 tbsp mayo-mustard, sweetcorn & chili flakes, "
    "microwaved bubbling over cucumber — 38g protein."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
