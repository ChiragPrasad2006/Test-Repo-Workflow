def format_dictionary_items(d: dict) -> list[str]:
    result = []

    for key, value in d.items():
        result.append(f"Key: {key}, Value: {value}")

    return result
