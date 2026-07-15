import random
import string


def generate_captain_code():
    """
    Generates a unique captain code.

    Example:
    MOTS26-A8K3P
    """

    characters = string.ascii_uppercase + string.digits

    random_part = "".join(
        random.choices(characters, k=5)
    )

    return f"MOTS26-{random_part}"
