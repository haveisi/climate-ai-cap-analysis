from agents.extraction_agent import extract_cap_info

with open("data/raw_caps/cap1.txt", "r", encoding="utf-8") as file:
    cap_text = file.read()

result = extract_cap_info(cap_text)

print(result)
print("Text length:", len(cap_text))