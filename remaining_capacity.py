import litellm

def context_window(model):
    info = litellm.get_model_info(model)
    return info.get("max_input_tokens") or info["max_tokens"]