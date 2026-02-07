# pododex/core/product_entity.py

from datetime import datetime
from typing import Dict, List

class ProductEntity:
    def __init__(self, name: str):
        self.name = name
        self.created_at = datetime.utcnow()

        # Identity
        self.identity = {
            "canonical_name": name,
            "aliases": [],
            "category": None,
        }

        # Understanding layers
        self.technical = {}
        self.human_experience = {
            "common_confusions": [],
            "delight_factors": [],
            "regret_factors": []
        }

        # Time awareness
        self.timeline = []

        # Confidence score (how well we understand this product)
        self.confidence = 0.0

    def snapshot(self) -> Dict:
        return {
            "name": self.name,
            "identity": self.identity,
            "technical": self.technical,
            "human_experience": self.human_experience,
            "timeline": self.timeline,
            "confidence": self.confidence
        }
