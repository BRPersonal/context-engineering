import litellm
from engine_config import MODEL, SYSTEM_PROMPT, SEARCH_TOOL


def count_fixed_overhead():
    probe = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "x"},
    ]
    prompt_only = litellm.token_counter(model=MODEL, messages=probe)
    with_tool = litellm.token_counter(model=MODEL, messages=probe, tools=[SEARCH_TOOL])
    return prompt_only, with_tool


if __name__ == "__main__":
    prompt_only, fixed_overhead = count_fixed_overhead()
    print(f"System prompt alone                 :{prompt_only} tokens")
    print(f"Tool schema adds                    :{fixed_overhead - prompt_only} tokens")
    print(f"Prompt + tool schema(Fixed Overhead):{fixed_overhead} tokens")
    