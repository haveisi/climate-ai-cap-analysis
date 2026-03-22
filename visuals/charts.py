import os
import csv
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_file = os.path.join(BASE_DIR, "outputs", "tables", "cap_summary.csv")
figures_folder = os.path.join(BASE_DIR, "outputs", "figures")

os.makedirs(figures_folder, exist_ok=True)

print("Reading CSV from:", input_file)
print("Saving figures to:", figures_folder)

cities = []
scores = []
risks = []
mitigation = []

with open(input_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cities.append(row["city"])
        scores.append(int(row["score"]))
        risks.append(int(row["risks_count"]))
        mitigation.append(int(row["mitigation_count"]))

print("Cities found:", cities)
print("Scores found:", scores)

score_chart = os.path.join(figures_folder, "cap_scores.png")
comparison_chart = os.path.join(figures_folder, "risks_vs_mitigation.png")
gap_chart = os.path.join(figures_folder, "risk_mitigation_gap.png")

plt.figure()
plt.bar(cities, scores)
plt.title("Climate Action Plan Scores")
plt.xlabel("Case")
plt.ylabel("Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(score_chart)
plt.close()

plt.figure()
plt.plot(cities, risks, marker="o", label="Risks")
plt.plot(cities, mitigation, marker="o", label="Mitigation")
plt.title("Risks vs Mitigation by Case")
plt.xlabel("Case")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig(comparison_chart)
plt.close()

gaps = [r - m for r, m in zip(risks, mitigation)]

plt.figure()
plt.bar(cities, gaps)
plt.title("Risk-Mitigation Gap")
plt.xlabel("Case")
plt.ylabel("Risk Count - Mitigation Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(gap_chart)
plt.close()

print("Saved:", score_chart)
print("Saved:", comparison_chart)
print("Saved:", gap_chart)
