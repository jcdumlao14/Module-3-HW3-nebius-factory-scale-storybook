import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.json"

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

config = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
csv_path = ROOT / config["orders_csv"]
batch_dir = ROOT / "batches"
batch_dir.mkdir(parents=True, exist_ok=True)

if not csv_path.is_file():
    raise FileNotFoundError(f"Orders CSV not found: {csv_path}")

with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

required = {"id", "name", "age", "wishlist", "wish", "greeting", "prompt"}
missing_columns = required - set(fieldnames or [])
if missing_columns:
    raise ValueError(f"Missing CSV columns: {sorted(missing_columns)}")

if len(rows) != config["total_orders"]:
    raise ValueError(
        f"Expected {config['total_orders']} orders, found {len(rows)}"
    )

ids = [row["id"].strip() for row in rows]
if any(not value for value in ids):
    raise ValueError("One or more orders have an empty ID.")
if len(ids) != len(set(ids)):
    raise ValueError("Duplicate order IDs detected.")

for index, row in enumerate(rows, start=1):
    for field in required:
        if not (row.get(field) or "").strip():
            raise ValueError(
                f"Order {index} ({row.get('id')}): missing {field}"
            )

group_size = int(config["group_size"])
if group_size < 1:
    raise ValueError("group_size must be at least 1.")

manifest = {
    "total_orders": len(rows),
    "group_size": group_size,
    "source_csv": csv_path.name,
    "source_sha256": sha256(csv_path),
    "max_concurrent_jobs": config["max_concurrent_jobs"],
    "live_execution": config["live_execution"],
    "live_picture_reviews": config["live_picture_reviews"],
    "groups": [],
}

for start in range(0, len(rows), group_size):
    group_number = start // group_size + 1
    group_rows = rows[start:start + group_size]
    output = batch_dir / f"batch-{group_number:02d}.csv"

    with output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(group_rows)

    manifest["groups"].append({
        "group": group_number,
        "file": str(output.relative_to(ROOT)),
        "count": len(group_rows),
        "order_ids": [r["id"] for r in group_rows],
        "sha256": sha256(output),
        "planned_interruption": (
            config["intentional_interruption"]["enabled"]
            and group_number == 1
        ),
        "pause_after_completed": (
            config["intentional_interruption"]["pause_after_completed"]
            if group_number == 1
            and config["intentional_interruption"]["enabled"]
            else None
        ),
    })

manifest_path = ROOT / "batch_manifest.json"
manifest_path.write_text(
    json.dumps(manifest, indent=2, ensure_ascii=False),
    encoding="utf-8",
)

print("=" * 64)
print("MODULE 3 OFFLINE BATCH PLAN")
print("=" * 64)
print(f"Source orders:       {len(rows)}")
print(f"Unique order IDs:    {len(set(ids))}")
print(f"Group size:          {group_size}")
print(f"Groups created:      {len(manifest['groups'])}")
print(f"Source SHA-256:      {manifest['source_sha256']}")
print()
for group in manifest["groups"]:
    print(
        f"Group {group['group']:02d}: "
        f"{group['count']:2d} orders | "
        f"{group['order_ids'][0]} to {group['order_ids'][-1]}"
        + (" | planned interruption after 5"
           if group["planned_interruption"] else "")
    )
print()
print(f"Manifest: {manifest_path}")
print("LIVE JOBS SUBMITTED: 0")
print("PICTURE REVIEWS CALLED: 0")
