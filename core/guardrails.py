def apply_guardrails(response: str) -> str:
    forbidden = ["diagnose", "prescribe", "dose", "mg", "treatment"]

    for f in forbidden:
        if f in response.lower():
            return " I can provide general medical information only, not diagnosis or treatment."

    return response