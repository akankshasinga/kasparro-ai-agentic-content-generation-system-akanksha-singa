class ProductPageAgent:
    def run(self, product):
        return {
            "product_name": product["name"],
            "overview": product["attributes"],
            "benefits": product["benefits"],
            "usage": {"instructions": product["usage"]},
            "safety": {"side_effects": product["safety"]},
            "price": product["price"]
        }
