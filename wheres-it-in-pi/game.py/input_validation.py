import re


def parse_integer(value, allow_grouped_commas=False):
    """Parse a whole number, optionally allowing correctly grouped commas."""
    if not isinstance(value, str):
        return None

    text = value.strip()
    if allow_grouped_commas:
        if re.fullmatch(r"[+-]?(?:\d+|\d{1,3}(?:,\d{3})+)", text) is None:
            return None
        text = text.replace(",", "")
    elif re.fullmatch(r"[+-]?\d+", text) is None:
        return None

    try:
        return int(text)
    except ValueError:
        return None


def is_in_range(value, minimum, maximum):
    """Return whether value is within the inclusive range."""
    return minimum <= value <= maximum
