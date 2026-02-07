# pododex/cognition/accretion.py

def accrete_from_interaction(product, intent: str, explanation: str):
    """
    Convert usage into permanent intelligence gain.
    """

    gains = []

    # 1. Intent reinforcement
    gains.append({
        "type": "intent_seen",
        "intent": intent
    })

    # 2. Explanation density
    gains.append({
        "type": "explanation_used",
        "length": len(explanation)
    })

    # 3. Structural maturity
    product.confidence = min(1.0, product.confidence + 0.01)

    product.timeline.append({
        "event": "accretion",
        "gains": gains
    })

    return product
