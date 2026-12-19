import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
manifest = json.loads(
    (ROOT / "batch_manifest.json").read_text(encoding="utf-8")
)

completed = set()
attempts = []
saved_before_recovery = set()
redrawn = set()

# Simulate the interrupted first Job.
first_group = manifest["groups"][0]
first_ids = first_group["order_ids"]
pause_after = first_group["pause_after_completed"]

initial_saved = first_ids[:pause_after]
saved_before_recovery.update(initial_saved)
completed.update(initial_saved)

attempts.append({
    "job": "group-01-initial",
    "type": "interrupted",
    "attempted_ids": initial_saved,
    "completed_count": len(initial_saved),
})

# Simulate recovery: submit only missing IDs.
missing = [
    order_id for order_id in first_ids
    if order_id not in saved_before_recovery
]

recovery_drawn = set(missing)
redrawn.update(recovery_drawn & saved_before_recovery)
completed.update(recovery_drawn)

attempts.append({
    "job": "group-01-recovery",
    "type": "replacement",
    "attempted_ids": missing,
    "completed_count": len(missing),
})

# Simulate the remaining seven groups.
for group in manifest["groups"][1:]:
    ids = group["order_ids"]
    completed.update(ids)
    attempts.append({
        "job": f"group-{group['group']:02d}",
        "type": "normal",
        "attempted_ids": ids,
        "completed_count": len(ids),
    })

expected = {
    order_id
    for group in manifest["groups"]
    for order_id in group["order_ids"]
}

missing_final = expected - completed
unexpected = completed - expected
duplicate_ids = sorted(redrawn)

report = {
    "mode": "OFFLINE_SIMULATION_ONLY",
    "expected_orders": len(expected),
    "completed_orders": len(completed),
    "missing_orders": sorted(missing_final),
    "unexpected_orders": sorted(unexpected),
    "initially_saved_before_recovery": len(saved_before_recovery),
    "recovery_orders": len(missing),
    "redrawn_saved_orders": duplicate_ids,
    "redrawn_saved_count": len(duplicate_ids),
    "simulated_jobs": len(attempts),
    "max_concurrent_jobs": 1,
    "attempts": attempts,
    "live_jobs_submitted": 0,
    "picture_reviews_called": 0,
}

output = ROOT / "recovery_rehearsal.json"
output.write_text(json.dumps(report, indent=2), encoding="utf-8")

print("=" * 64)
print("MODULE 3 RECOVERY REHEARSAL")
print("=" * 64)
print(f"Expected orders:                 {len(expected)}")
print(f"Completed orders:                {len(completed)}")
print(f"Initially saved before recovery:{len(saved_before_recovery):>4}")
print(f"Orders submitted for recovery:   {len(missing)}")
print(f"Previously saved orders redrawn: {len(duplicate_ids)}")
print(f"Simulated Jobs:                  {len(attempts)}")
print(f"Maximum concurrent Jobs:         1")
print(f"Missing orders:                  {len(missing_final)}")
print(f"Unexpected orders:               {len(unexpected)}")
print("-" * 64)

if missing_final or unexpected or duplicate_ids:
    print("RESULT: FAIL")
    raise SystemExit(1)

print("RESULT: PASS")
print("NOTE: This is a simulation, not evidence of actual GPU execution.")
print("Live Jobs submitted: 0")
print("Picture reviews called: 0")
print(f"Report: {output}")
