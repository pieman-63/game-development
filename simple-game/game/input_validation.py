def parse_integer(value):
    """Return an integer for whole-number input, or None if invalid."""
    try:
        return int(value.strip())
    except (AttributeError, ValueError):
        return None
