import csv
from pathlib import Path
from typing import Iterable, Dict, Any

OUT = Path("/data/out")  # monte esse volume no compose
OUT.mkdir(parents=True, exist_ok=True)

def upsert_items(rows: Iterable[Dict[str, Any]], name="items.csv"):
    path = OUT / name
    rows = list(rows)
    if not rows:
        return str(path)
    header = sorted(rows[0].keys())
    write_header = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        if write_header:
            w.writeheader()
        for row in rows:
            w.writerow(row)
    return str(path)
