# pododex/ingestion/name_seed.py

from core.product_entity import ProductEntity

def seed_product_by_name(product_name: str) -> ProductEntity:
    """
    Entry point: user types ONLY a name.
    Everything else unfolds.
    """
    product = ProductEntity(product_name)

    # Step 1: classify intent-less identity
    product.identity["canonical_name"] = product_name

    return product
