def remove_duplicate_values(d: dict) -> dict:
    result = {}
    seen = set()

    for key, value in d.items():
        if value not in seen:
            result[key] = value
            seen.add(value)

    return result
