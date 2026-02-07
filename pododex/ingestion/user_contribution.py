# pododex/ingestion/user_contribution.py

from datetime import datetime

def add_user_experience(product, experience_type: str, content: str):
    """
    experience_type:
    - confusion
    - delight
    - regret
    """

    if experience_type == "confusion":
        product.human_experience["common_confusions"].append(content)

    elif experience_type == "delight":
        product.human_experience["delight_factors"].append(content)

    elif experience_type == "regret":
        product.human_experience["regret_factors"].append(content)

    product.timeline.append({
        "event": f"user_{experience_type}",
        "content": content,
        "timestamp": datetime.utcnow().isoformat(),
        "confidence_gain": 0.05
    })

    product.confidence += 0.05
    return product
