# pododex/cognition/confidence_scorer.py

def recompute_confidence(product):
    """
    Confidence grows with:
    - time
    - diversity of experiences
    - corroboration
    """

    base = 0.1
    experience_weight = (
        len(product.human_experience["common_confusions"]) +
        len(product.human_experience["delight_factors"]) +
        len(product.human_experience["regret_factors"])
    ) * 0.05

    timeline_weight = len(product.timeline) * 0.02

    product.confidence = min(1.0, base + experience_weight + timeline_weight)
    return product
