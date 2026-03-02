from core.llm_client import LLMClient
from core.prompts import SYSTEM_PROMPT
from core.guardrails import apply_guardrails

llm = LLMClient()

def explain_lab(lab_text: str):
    prompt = SYSTEM_PROMPT + f"\nLab results: {lab_text}\nExplain to the user:"
    response = llm.generate(prompt)
    return apply_guardrails(response)