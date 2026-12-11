import os
from pathlib import Path

ENTRY = "Frozen peas, mint, feta: blitz peas warm until silky, fold in crumbled feta and torn mint — sweet, salty, vivid, like a spring tasting menu."

assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 160

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
