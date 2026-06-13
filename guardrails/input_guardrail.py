import re

def validate_input(query: str):
    """
    Blocks invalid / unsafe / empty inputs
    """

    if not query or len(query.strip()) == 0:
        return False, "Empty query not allowed"

    if len(query) > 500:
        return False, "Query too long"

    # basic injection / junk filtering
    bad_patterns = [
        r"<script>",
        r"SELECT .* FROM",
        r"DROP TABLE",
    ]

    for pattern in bad_patterns:
        if re.search(pattern, query, re.IGNORECASE):
            return False, "Unsafe query detected"

    return True, query