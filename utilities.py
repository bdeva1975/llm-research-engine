import json
import re

def to_obj(s):  # A
    try:
        return json.loads(s)
    except Exception:
        pass
    try:
        # B Strip markdown code fences if LLM wraps output in ```json ... ```
        clean = re.sub(r"```(?:json)?", "", s).strip().rstrip("`").strip()
        return json.loads(clean)
    except Exception:
        return {}

# A First attempt: direct JSON parse
# B Second attempt: strip markdown fences that some LLMs emit before parsing