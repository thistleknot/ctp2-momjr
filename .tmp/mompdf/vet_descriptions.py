"""vet_descriptions.py - read-only audit: do recent arxiv papers have image descriptions?

Scratch probe. NO GOVERNING SPEC. Basis: operator 2026-12-18 ("vet the scheduled arxiv extraction").
Usage: python -I vet_descriptions.py <post_processed_dir> [n_newest]
Guarantee: reads CSVs only; writes nothing. Prints one line per paper and a total.
"""
import csv
import sys
import time
from pathlib import Path

csv.field_size_limit(1 << 30)

folder = Path(sys.argv[1])
newest_count = int(sys.argv[2]) if len(sys.argv) > 2 else 40
paper_csvs = [p for p in folder.glob("*.csv")]
paper_csvs.sort(key=lambda p: p.stat().st_mtime, reverse=True)

total_rows = total_empty = 0
for path in paper_csvs[:newest_count]:
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    empty = sum(1 for row in rows if not (row.get("description") or "").strip())
    total_rows += len(rows)
    total_empty += empty
    stamp = time.strftime("%Y-%m-%d %H:%M", time.localtime(path.stat().st_mtime))
    print(f"{stamp} {path.name:28s} images={len(rows):4d} empty_description={empty:4d}")
print(f"TOTAL newest {min(newest_count, len(paper_csvs))} papers: images={total_rows} empty={total_empty}")

# Discriminator: a non-empty description can still be a failure placeholder or a one-line stub.
lengths = []
for path in paper_csvs[:newest_count]:
    with open(path, newline="", encoding="utf-8") as handle:
        lengths += [len((row.get("description") or "").strip()) for row in csv.DictReader(handle)]
lengths.sort()
if lengths:
    print("description chars: min", lengths[0], "p10", lengths[len(lengths) // 10],
          "median", lengths[len(lengths) // 2], "max", lengths[-1], "| under 40 chars:",
          sum(1 for n in lengths if n < 40))
with open(paper_csvs[0], newline="", encoding="utf-8") as handle:
    for row in list(csv.DictReader(handle))[:2]:
        print("SAMPLE", paper_csvs[0].name, "image", row.get("image_index"), "|",
              (row.get("description") or "")[:260].replace("\n", " "))
