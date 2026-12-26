from google import genai
from app.core.config import settings

SYSTEM_INSTRUCTION = """
You are an expert data analyst. Interpret only the supplied Python-computed
statistics. Never invent values. Distinguish correlation from causation.
Do not infer sensitive attributes or claim that a pattern proves a cause.
State uncertainty and limitations clearly. Give concise, actionable insights.
"""

def generate_report(context: dict) -> str:
    if not settings.gemini_api_key:
        return (
            "Gemini is not configured. Add GEMINI_API_KEY to backend/.env "
            "and restart the backend. The computed dataset profile and charts "
            "are still available."
        )

    client = genai.Client(api_key=settings.gemini_api_key)
    prompt = f"""
Analyse this dataset using only the computed results below.

Return Markdown with:
1. Executive summary
2. Dataset overview
3. Data quality
4. Numerical and categorical findings
5. Relationships and potential anomalies
6. Recommendations (only where justified)
7. Limitations

Computed results:
{context}
"""
    response = client.interactions.create(
        model=settings.gemini_model,
        system_instruction=SYSTEM_INSTRUCTION,
        input=prompt,
    )
    return response.output_text or "Gemini returned an empty report."
