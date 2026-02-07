EXPLANATION_MODES = [
    "explore",     # curiosity
    "learn",       # student
    "compare",     # evaluator
    "buy",         # decision maker
]
# pododex/cognition/explanation_engine.py

def explain_product(product, intent: str = "explore") -> str:
    """
    Generate intent-aware explanation of a product.
    """

    name = product.name
    tech = product.technical
    experience = product.human_experience
    confidence = round(product.confidence, 2)

    if intent == "learn":
        return (
            f"{name} is best understood by how people actually use it.\n\n"
            f"Common confusions:\n"
            f"- " + "\n- ".join(experience["common_confusions"]) + "\n\n"
            f"This product is currently understood with confidence {confidence}."
        )

    if intent == "compare":
        return (
            f"When comparing {name}, focus less on specs and more on trade-offs.\n\n"
            f"Delight factors:\n"
            f"- " + "\n- ".join(experience["delight_factors"]) + "\n\n"
            f"Regret factors:\n"
            f"- " + "\n- ".join(experience["regret_factors"])
        )

    if intent == "buy":
        return (
            f"{name} is a good choice *if* your priorities match its strengths.\n\n"
            f"Known delights:\n"
            f"- " + "\n- ".join(experience["delight_factors"]) + "\n\n"
            f"Known regrets:\n"
            f"- " + "\n- ".join(experience["regret_factors"]) + "\n\n"
            f"Decision confidence level: {confidence}"
        )

    # default: explore
    return (
        f"{name} is a living product with evolving understanding.\n\n"
        f"People are still learning how it fits into their lives.\n"
        f"Current understanding confidence: {confidence}"
    )
