from pydantic import BaseModel, Field, field_validator, model_validator
from datetime import datetime

class Diagnosis(BaseModel):
    condition: str
    severity: str
    @field_validator("severity")
    @classmethod
    def validate_severity(cls, value: str):
        allowed = ["Mild", "Medium", "Severe"]
        value = value.capitalize()
        if value not in allowed:
            raise ValueError("Invalid Severity")
        return value

class Medication(BaseModel):
    name: str
    dosage_mg: int = Field(gt = 0)

class PatientInfo(BaseModel):
    name: str
    age: int = Field(gt = 0)
    phone: str | None = None

class MedicalRecord(BaseModel):
    patient_info: PatientInfo
    diagnosis: Diagnosis
    medication: Medication
    created_on: datetime = Field(default_factory = datetime.now)

   

    @model_validator(mode="after")
    def validate_record(self):
        if (self.diagnosis.condition.lower() == "heart attack" 
        and 
        self.diagnosis.severity.lower() == "mild"):
            raise ValueError("Heart attack cannot be mild")
        return self

record = MedicalRecord(
    patient_info = PatientInfo(name="John", age=45, phone = "1234567890"),
    diagnosis = Diagnosis(condition="Heart Attack", severity="Severe"),
    medication = Medication(name="Aspirin", dosage_mg = 100)
)

print(record)
print(record.model_dump())