def generate_usage_block(usage):
    """
    Input:
        usage: str
    Output:
        Dict[str, str]
    Responsibility:
        Standardize usage instructions
    Side effects:
        None
    """
    if not isinstance(usage, str):
        raise ValueError("generate_usage_block: usage must be a string")

    return {
        "instructions": usage
    }
