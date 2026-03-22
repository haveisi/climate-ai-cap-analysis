import os
import json
import csv

# Project root = one folder above this file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_folder = os.path.join(BASE_DIR, "outputs", "json")
output_folder = os.path.join(BASE_DIR, "outputs", "tables")
output_file = os.path.join(output_folder, "cap_summary.csv")

os.makedirs(output_folder, exist_ok=True)

rows = []

for file_name in os.listdir(input_folder):
    if file_name.endswith(".json"):
        with open(os.path.join(input_folder, file_name), "r", encoding="utf-8") as f:
            data = json.load(f)

        row = {
            "city": data.get("city", ""),
            "drivers_count": len(data.get("drivers", [])),
            "risks_count": len(data.get("risks", [])),
            "mitigation_count": len(data.get("mitigation", [])),
            "adaptation_count": len(data.get("adaptation", [])),
            "resilience_count": len(data.get("resilience", [])),

            # 🔥 NEW SCORE
            "score": (
                    len(data.get("mitigation", [])) +
                    len(data.get("adaptation", [])) +
                    len(data.get("resilience", []))
            )
        }

        rows.append(row)

# ✅ SORT AFTER LOOP (important)
rows = sorted(rows, key=lambda x: x["score"], reverse=True)

# 💾 Save CSV
with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = rows[0].keys()
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(rows)

print(f"Saved table: {output_file}")
