# pododex/cognition/product_graph.py

class ProductGraph:
    def __init__(self):
        self.graph = {}

    def add_product(self, product_name: str):
        if product_name not in self.graph:
            self.graph[product_name] = []

    def link_products(self, source: str, target: str, relation: str):
        """
        relation: alternative_to | complements | successor_of | predecessor_of | similar_to
        """
        self.add_product(source)
        self.add_product(target)

        self.graph[source].append({
            "target": target,
            "relation": relation
        })

    def get_relations(self, product_name: str):
        return self.graph.get(product_name, [])
def inherit_experience(product, graph: ProductGraph, all_products: dict):
    """
    Borrow partial understanding from related products.
    """

    relations = graph.get_relations(product.name)

    for link in relations:
        target_name = link["target"]
        relation = link["relation"]

        related = all_products.get(target_name)
        if not related:
            continue

        # inherit only weak signals
        for confusion in related["human_experience"]["common_confusions"]:
            if confusion not in product.human_experience["common_confusions"]:
                product.human_experience["common_confusions"].append(
                    f"(via {relation} → {target_name}) {confusion}"
                )

    return product
