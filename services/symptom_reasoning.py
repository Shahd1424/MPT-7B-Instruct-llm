from core.llm_client import LLMClient
from core.prompts import SYSTEM_PROMPT
from core.guardrails import apply_guardrails

llm = LLMClient()

def analyze_symptoms(symptoms: str):
    prompt = SYSTEM_PROMPT + f"\nUser symptoms: {symptoms}\nExplain safely:"
    response = llm.generate(prompt)
    return apply_guardrails(response)