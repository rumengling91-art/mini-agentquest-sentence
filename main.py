import os
import re

# The bounty takes one sentence of 1 to 240 characters (RULES.txt); fail
# loudly in the sandbox instead of handing in a line the gate would refuse.
MAX_CHARS = 240

ENTRY = "Give every new minter a 'First Check-in' streak badge that unlocks a shareable card, so each daily check-in becomes a post that brings in the next minter."

def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    if len(sentences) != 1:
        raise ValueError(f"entry must be exactly one sentence, found {len(sentences)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))

if __name__ == "__main__":
    main()
