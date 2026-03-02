from core.llm_client import LocalLLM
from core.prompts import NEXT_STEPS_PROMPT
from core.guardrails import validate_output, inject_disclaimer

llm = LocalLLM()

def suggest_next_steps(symptoms: str):
    prompt = NEXT_STEPS_PROMPT.format(symptoms)
    response = llm.generate_response(prompt)
    response = validate_output(response)
    return inject_disclaimer(response)