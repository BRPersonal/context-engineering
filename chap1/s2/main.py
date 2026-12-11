import litellm
from common.engine_config import MODEL, SYSTEM_PROMPT

SCRATCHPAD = []


def write_scratchpad(line):
    SCRATCHPAD.append(line)


def turn_messages(include_scratchpad):
    user = "Continue with the checkout latency incident."
    if include_scratchpad:
        user += "\nChecked so far:\n" + "\n".join(SCRATCHPAD)
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user}]


if __name__ == "__main__":
    for turn in range(1, 6):
        write_scratchpad(f"turn {turn}: checked note-{turn} for the checkout rollback steps")
        resent = litellm.token_counter(model=MODEL, messages=turn_messages(True))
        written = litellm.token_counter(model=MODEL, messages=turn_messages(False))
        print(f"turn {turn}: resend-every-turn={resent} tokens | write-to-scratchpad={written} tokens")

