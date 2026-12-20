def parse_integer(value):
    """Return an integer for valid whole-number input, otherwise None."""
    try:
        return int(value.strip())
    except (AttributeError, ValueError):
        return None


def is_in_range(value, minimum, maximum):
    """Check whether an integer is within an inclusive range."""
    return minimum <= value <= maximum


def prompt_non_empty(prompt):
    """Prompt until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")
