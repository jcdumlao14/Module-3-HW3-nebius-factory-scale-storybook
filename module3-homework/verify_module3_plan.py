import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

config = json.loads((ROOT / "config.json").read_text(encoding="utf-8-sig"))
manifest = json.loads((ROOT / "batch_manifest.json").read_text(encoding="utf-8"))

source = ROOT / config["orders_csv"]
original_rows = read_csv(source)

assert digest(source) == manifest["source_sha256"], "Source CSV changed!"
assert len(original_rows) == manifest["total_orders"], "Source row count changed!"

original_ids = [r["id"] for r in original_rows]
collected_ids = []
total_rows = 0

print("=" * 64)
print("MODULE 3 BATCH INTEGRITY AUDIT")
print("=" * 64)

for group in manifest["groups"]:
    path = ROOT / group["file"]
    assert path.is_file(), f"Missing batch file: {path}"
    assert digest(path) == group["sha256"], f"Batch hash mismatch: {path}"

    batch_rows = read_csv(path)
    batch_ids = [r["id"] for r in batch_rows]

    assert len(batch_rows) == group["count"], f"Wrong row count: {path}"
    assert batch_ids == group["order_ids"], f"ID order mismatch: {path}"

    start = sum(g["count"] for g in manifest["groups"][:group["group"] - 1])
    expected_rows = original_rows[start:start + group["count"]]
    assert batch_rows == expected_rows, f"Content mismatch: {path}"

    collected_ids.extend(batch_ids)
    total_rows += len(batch_rows)

    print(
        f"PASS | Group {group['group']:02d} | "
        f"{len(batch_rows)} orders | SHA-256 verified"
    )

assert total_rows == len(original_rows), "Total row count mismatch!"
assert collected_ids == original_ids, "Group coverage/order mismatch!"
assert len(collected_ids) == len(set(collected_ids)), "Duplicate IDs found!"
assert config["live_execution"] is False, "Live execution must remain disabled!"
assert config["live_picture_reviews"] is False, "Live reviews must remain disabled!"

print("-" * 64)
print(f"Original orders:       {len(original_rows)}")
print(f"Grouped orders:        {total_rows}")
print(f"Unique grouped IDs:    {len(set(collected_ids))}")
print(f"Missing orders:        {len(set(original_ids) - set(collected_ids))}")
print(f"Unexpected orders:     {len(set(collected_ids) - set(original_ids))}")
print("Original CSV:          UNCHANGED")
print("Group contents:        VERIFIED")
print("Live execution:        DISABLED")
print("Live picture reviews:  DISABLED")
print("=" * 64)
print("RESULT: ALL INTEGRITY CHECKS PASSED")
