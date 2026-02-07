# pododex/storage/product_store.py

PRODUCT_DB = {}

def save_product(product):
    PRODUCT_DB[product.name] = product.snapshot()

def get_product(name):
    return PRODUCT_DB.get(name)
