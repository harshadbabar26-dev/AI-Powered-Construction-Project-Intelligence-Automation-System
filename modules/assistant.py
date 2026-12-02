import os

def answer_question(question, context):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        # Transparent extractive fallback: show relevant lines, do not pretend this is an LLM answer.
        terms = [w.lower() for w in question.split() if len(w) > 3]
        lines = [line.strip() for line in context.splitlines() if line.strip()]
        scored = sorted(
            ((sum(term in line.lower() for term in terms), line) for line in lines),
            reverse=True
        )
        matches = [line for score, line in scored[:8] if score > 0]
        if not matches:
            matches = lines[:5]
        return " **Demo retrieval (no Gemini API key configured).** Relevant document excerpts:\n\n" + "\n\n".join(f"- {m[:700]}" for m in matches)
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        prompt = (
            "Answer only using the supplied project-document context. If information is absent, say so. "
            "Do not invent quantities, dates, clauses or rates.\n\n"
            f"CONTEXT:\n{context[:25000]}\n\nQUESTION:\n{question}"
        )
        response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        return response.text or "The model returned an empty response."
    except Exception as e:
        return f"Gemini request failed: {e}. Check your API key and model access."
