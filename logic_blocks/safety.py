def generate_safety_block(safety):
    """
    Input:
        safety: str
    Output:
        Dict[str, str]
    Responsibility:
        Normalize safety and side effects information
    Side effects:
        None
    """
    if not isinstance(safety, str):
        raise ValueError("generate_safety_block: safety must be a string")

    return {
        "side_effects": safety
    }
