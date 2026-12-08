import os

MODEL = os.environ.get("LLM_MODEL", "gemini/gemini-2.5-flash")

SYSTEM_PROMPT = """You are the on-call assistant for the platform team.
Answer incident questions only from the retrieved runbooks and postmortems.
Every step or claim must carry an inline citation in the form [doc_id].
If the notes do not support an answer, say so instead of guessing."""

SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "search_documents",
        "description": "Search the team's runbooks and postmortems and return the top matching notes with their doc_id and text.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search text."},
                "top_k": {"type": "integer", "description": "How many notes to return."},
            },
            "required": ["query", "top_k"],
        },
    },
}