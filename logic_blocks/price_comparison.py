def price_comparison_block(price_a, price_b):
    """
    Input:
        price_a: int
        price_b: int
    Output:
        Dict[str, int | str]
    Responsibility:
        Normalize and compare prices
    Side effects:
        None
    """
    if not isinstance(price_a, int) or not isinstance(price_b, int):
        raise ValueError("price_comparison_block: prices must be integers")

    return {
        "product_a": price_a,
        "product_b": price_b,
        "currency": "INR"
    }
