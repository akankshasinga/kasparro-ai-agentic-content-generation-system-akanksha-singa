from logic_blocks.ingredient_comparison import compare_ingredients_block
from logic_blocks.price_comparison import price_comparison_block
from templates.comparison_template import comparison_template

class ComparisonPageAgent:
    def run(self, product):
        fictional = {
            "name": "RadiantPlus Serum",
            "ingredients": ["Vitamin C", "Glycerin"],
            "concentration": "8% Vitamin C",
            "price": "₹649",
            "is_fictional": True
        }

        if not fictional.get("is_fictional"):
            raise ValueError("Comparison product must be fictional")

        ingredient_cmp = compare_ingredients_block(
            product["attributes"]["ingredients"],
            fictional["ingredients"]
        )

        price_cmp = price_comparison_block(
            product["price"]["amount"],
            649
        )

        return comparison_template(
            {
                "name": product["name"],
                "ingredients": product["attributes"]["ingredients"],
                "concentration": product["attributes"]["concentration"],
                "price": product["price"]["raw"]
            },
            fictional,
            ingredient_cmp,
            price_cmp
        )
