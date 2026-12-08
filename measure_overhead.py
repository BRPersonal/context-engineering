import litellm
from engine_config import MODEL, SYSTEM_PROMPT, SEARCH_TOOL


def count_fixed_overhead():
    probe = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "x"},
    ]
    prompt_only = litellm.token_counter(model=MODEL, messages=probe) #prompt alone
    fixed_overhead = litellm.token_counter(model=MODEL, 
                                messages=probe, tools=[SEARCH_TOOL]) #prompt + tool schema
    return prompt_only, fixed_overhead