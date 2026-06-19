import os
from dotenv import load_dotenv
from groq import Groq
import asyncio
from pydantic import ( BaseModel, Field, field_validator)
from tenacity import (retry, stop_after_attempt, wait_exponential)

load_dotenv()
client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)

class ClinicalSummary(BaseModel):
    condition: str = Field(min_length = 3)
    severity: str = Field(min_length = 3)

    @field_validator("severity")
    @classmethod
    def validate_severity(cls, value: str):
        allowed = ["Mild", "High", "Low"]
        if value == "Severe":
            value = "High"
        if value not in allowed:
            raise ValueError("Invalid Severity")
        
        return value

@retry(
    stop = stop_after_attempt(3),
    wait = wait_exponential(min=1, max=10)
)



async def analyze_patient(note: str) -> ClinicalSummary:
    print(f"Analyzing patient note: {note}")

    await asyncio.sleep(2)
    
    response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": """
            Extract ONLY the primary condition and severity.
                1. Primary medical condition
                2. Severity

                Return EXACTLY ONE LINE.

                condition|severity

                Examples:
                Fever|Mild
                
                Do not return multiple conditions.
                Do not return explanations.
            """
        },
        {
            "role": "user",
            "content": note
        }
    ]
)
    result = response.choices[0].message.content
    print(result)

    condition, severity = result.split("|")

    return ClinicalSummary(condition = condition.strip(), severity = severity.strip())


async def main():
    patients = [
    "Patient has fever and cough",
    "Patient reports chest pain",
    "Patient has headache and dizziness"
]
    tasks = [analyze_patient(p) for p in patients]
    results = await asyncio.gather(*tasks)

    print(results)


if __name__ == "__main__":
    asyncio.run(main())