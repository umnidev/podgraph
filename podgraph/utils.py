import re

def cypher_safe_label(label: str) -> str:
    """
    Return a Cypher label safely quoted in backticks.
    Allows letters, digits, underscore, and dash.
    (Tighten the regex if you want fewer chars.)
    Always backticks so dashes etc. work uniformly.
    """
    if not isinstance(label, str):
        raise ValueError("Label must be a string.")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", label):
        raise ValueError(f"Illegal label characters in: {label!r}")
    safe = label.replace("`", "``")
    return f"`{safe}`"


