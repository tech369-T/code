# pododex/cognition/auto_expand.py

def detect_expansion_need(product):
    """
    Decide if product understanding is incomplete.
    """

    confusions = len(product.human_experience["common_confusions"])

    if confusions >= 3 and product.confidence < 0.6:
        return True

    return False
