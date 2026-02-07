# pododex/cognition/intent_path.py

def suggest_next_products(product_name, intent, graph, max_suggestions=3):
    """
    Use intent + product graph to suggest future-aligned products.
    """

    relations = graph.get_relations(product_name)
    suggestions = []

    for link in relations:
        if intent == "upgrade" and link["relation"] == "successor_of":
            suggestions.append(link["target"])

        if intent == "explore" and link["relation"] in ["alternative_to", "similar_to"]:
            suggestions.append(link["target"])

        if intent == "expand" and link["relation"] == "complements":
            suggestions.append(link["target"])

    return suggestions[:max_suggestions]
