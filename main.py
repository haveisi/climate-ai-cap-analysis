from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

folder = "data/raw_caps"
output_folder = "outputs/json"

# ✅ ADD IT HERE (before loop)
os.makedirs(output_folder, exist_ok=True)

# 🔁 Loop over CAP files
for file_name in os.listdir(folder):
    if file_name.endswith(".txt"):

        with open(os.path.join(folder, file_name), "r", encoding="utf-8") as f:
            text = f.read()

        print(f"\n--- Processing {file_name} ---\n")

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"""
Extract structured information from this Climate Action Plan.

Return ONLY valid JSON with this structure:
{{
  "city": "",
  "drivers": [],
  "risks": [],
  "mitigation": [],
  "adaptation": [],
  "resilience": []
}}

Text:
{text[:4000]}
"""
        )

        output = response.output_text.strip()
        output = output.replace("```json", "").replace("```", "").strip()

        data = json.loads(output)

        output_file = os.path.join(
            output_folder,
            file_name.replace(".txt", ".json")
        )

        with open(output_file, "w", encoding="utf-8") as jf:
            json.dump(data, jf, indent=2)

        print(f"Saved: {output_file}")