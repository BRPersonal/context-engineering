import litellm
from engine_config import MODEL
from measure_overhead import count_fixed_overhead


def context_window(model):
    info = litellm.get_model_info(model)
    return info.get("max_input_tokens") or info["max_tokens"]


if __name__ == "__main__":
    window = context_window(MODEL)
    _, fixed_overhead = count_fixed_overhead()
    remaining = window - fixed_overhead
    print(f"Context window:     {window:,} tokens")
    print(f"Fixed overhead:     {fixed_overhead:,} tokens")
    print(f"Remaining capacity: {remaining:,} tokens")