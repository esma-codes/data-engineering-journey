import json

from pathlib import Path


base_dir = Path(__file__).resolve().parent

file_path = base_dir / "data" / "raw" / "nyc_311_api.jsonl"

record_count = 0
unique_ids = set()

with file_path.open("r", encoding="utf-8") as file:

    for line in file:

        record = json.loads(line)

        if not isinstance(record, dict):
            raise ValueError("Expected a dictionary.")

        if not record.get("unique_key"):
            raise ValueError("Missing unique key.")

        if not record.get("created_date"):
            raise ValueError("Missing created date.")

        unique_ids.add(record["unique_key"])

        record_count += 1


duplicate_count = record_count - len(unique_ids)

print(f"Total records: {record_count}")
print(f"Unique IDs: {len(unique_ids)}")
print(f"Duplicate IDs: {duplicate_count}")

if record_count != 2500:
    raise ValueError("Unexpected record count.")

if duplicate_count > 0:
    raise ValueError("Duplicate records detected.")

print("Data integrity test passed.")
