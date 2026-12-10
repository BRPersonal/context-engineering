import litellm
from engine_config import MODEL, SYSTEM_PROMPT, SEARCH_TOOL
from note_store import search_documents
from remaining_capacity import context_window

QUERY = "Checkout latency spiked at 14:05. What changed, and what should we roll back?"

# We define build_messages(), which retrieves the top notes, formats each as
# [doc_id] text, and places them before the question in the user message. 
def build_messages(query, top_k=5):
    notes = search_documents(query, top_k)
    evidence = "\n".join(f"[{n['doc_id']}] {n['text']}" for n in notes)
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Notes:\n{evidence}\n\nQuestion: {query}"},
    ]


if __name__ == "__main__":
    messages = build_messages(QUERY)
    estimate = litellm.token_counter(model=MODEL, messages=messages, tools=[SEARCH_TOOL])

    response = litellm.completion(
      model=MODEL,
      messages=messages,
      tools=[SEARCH_TOOL],
      tool_choice="none",
      max_tokens=1024
    )
    usage = response.usage

    print(f"Local estimate:     {estimate} input tokens")
    print(f"Provider billed:    {usage.prompt_tokens} input tokens")
    print(f"Output tokens:      {usage.completion_tokens}")
    print(f"Input-to-output:    {usage.prompt_tokens / max(usage.completion_tokens, 1):.1f} : 1")
    print("\nAnswer:\n" + (response.choices[0].message.content or "(no text returned)"))