from fastapi import APIRouter
from services.symptom_reasoning import analyze_symptoms
from services.lab_explanation import explain_lab
from services.next_steps import next_safe_steps

router = APIRouter()

@router.post("/symptoms")
def symptoms_api(data: dict):
    return {"response": analyze_symptoms(data["text"])}

@router.post("/lab")
def lab_api(data: dict):
    return {"response": explain_lab(data["text"])}

@router.post("/next")
def next_api(data: dict):
    return {"response": next_safe_steps(data["text"])}