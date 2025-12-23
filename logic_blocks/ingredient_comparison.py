def compare_ingredients_block(ingredients_a, ingredients_b):
    """
    Input:
        ingredients_a: List[str]
        ingredients_b: List[str]
    Output:
        Dict[str, List[str]]
    Responsibility:
        Compare ingredient lists between two products
    Side effects:
        None
    """
    if not isinstance(ingredients_a, list) or not isinstance(ingredients_b, list):
        raise ValueError("compare_ingredients_block: inputs must be lists")

    set_a = set(ingredients_a)
    set_b = set(ingredients_b)

    return {
        "common": sorted(list(set_a & set_b)),
        "unique_to_product_a": sorted(list(set_a - set_b)),
        "unique_to_product_b": sorted(list(set_b - set_a))
    }
