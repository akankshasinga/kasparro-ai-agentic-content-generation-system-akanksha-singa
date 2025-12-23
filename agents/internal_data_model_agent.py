class InternalDataModelAgent:
    """
    Responsibility:
    - Parse raw product input
    - Normalize and validate fields
    - Produce a canonical, internal product schema
    - No content generation, no formatting logic

    Input:
    - raw: dict (raw product data)

    Output:
    - canonical_product: dict (normalized internal representation)
    """

    SCHEMA_VERSION = "1.0"

    def run(self, raw: dict) -> dict:
        # ---- Basic validation ----
        required_fields = [
            "product_name",
            "concentration",
            "skin_type",
            "key_ingredients",
            "benefits",
            "how_to_use",
            "side_effects",
            "price"
        ]

        for field in required_fields:
            if field not in raw:
                raise ValueError(f"InternalDataModelAgent: Missing required field '{field}'")

        # ---- Normalize price ----
        raw_price = raw["price"]
        if not isinstance(raw_price, str) or not raw_price.startswith("₹"):
            raise ValueError("InternalDataModelAgent: Price must be a string starting with '₹'")

        try:
            price_amount = int(raw_price.replace("₹", "").strip())
        except ValueError:
            raise ValueError("InternalDataModelAgent: Price amount must be numeric")

        # ---- Canonical product object ----
        canonical_product = {
            "schema_version": self.SCHEMA_VERSION,
            "name": raw["product_name"],
            "attributes": {
                "concentration": raw["concentration"],
                "skin_types": list(raw["skin_type"]),
                "ingredients": list(raw["key_ingredients"])
            },
            "benefits": list(raw["benefits"]),
            "usage": raw["how_to_use"],
            "safety": raw["side_effects"],
            "price": {
                "currency": "INR",
                "amount": price_amount,
                "raw": raw_price
            }
        }

        return canonical_product
