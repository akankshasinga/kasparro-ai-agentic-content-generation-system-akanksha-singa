def comparison_template(a, b, ingredient_cmp, price_cmp):
    if not b.get("is_fictional"):
        raise ValueError("Comparison template requires fictional product")

    return {
        "comparison": {
            "product_a": a,
            "product_b": b,
            "ingredient_comparison": ingredient_cmp,
            "price_comparison": price_cmp
        }
    }
