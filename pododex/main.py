# main.py

from ingestion.name_seed import seed_product_by_name
from ingestion.web_extractor import enrich_from_web
from ingestion.user_contribution import add_user_experience
from cognition.confidence_scorer import recompute_confidence
from storage.product_store import save_product, get_product
from cognition.product_graph import ProductGraph, inherit_experience
from storage.product_store import PRODUCT_DB

# 1. Birth the product (name-only entry)
product = seed_product_by_name("MacBook Air M1")

# 2. Enrich with basic web intelligence
product = enrich_from_web(product)

# 3. Add real human experience
product = add_user_experience(
    product,
    "delight",
    "It was so good"
)

# 4. Recompute confidence honestly
product = recompute_confidence(product)

# 5. Persist product memory
save_product(product)
graph = ProductGraph()

graph.link_products(
    "MacBook Air M1",
    "MacBook Air M2",
    "successor_of"
)

product = inherit_experience(
    product,
    graph,
    PRODUCT_DB
)


# 6. Observe the organism
print(get_product("MacBook Air M1"))
from cognition.explanation_engine import explain_product

print("\n--- LEARN MODE ---")
print(explain_product(product, intent="learn"))

print("\n--- BUY MODE ---")
print(explain_product(product, intent="buy"))

