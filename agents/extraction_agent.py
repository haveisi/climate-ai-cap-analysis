from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_cap_info(text):

    if not text or len(text.strip()) == 0:
        return "Error: No CAP text provided."

    prompt = f"""
You are an expert in climate policy analysis.

Analyze the following Climate Action Plan (CAP) text and extract:

1. Drivers (economic, policy, environmental motivations)
2. Climate impacts and risks
3. Mitigation strategies
4. Adaptation strategies
5. Resilience elements

Return clear bullet points.

CAP TEXT:
---------------------
{text[:4000]}
---------------------
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text