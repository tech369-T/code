# pododex/core/intent_map.py

INTENT_MAP = {
    "learn": ["what is", "how it works", "explain"],
    "compare": ["vs", "difference", "better"],
    "buy": ["price", "best", "recommend"]
}

def detect_intent(query: str) -> str:
    query = query.lower()
    for intent, keywords in INTENT_MAP.items():
        if any(k in query for k in keywords):
            return intent
    return "explore"
