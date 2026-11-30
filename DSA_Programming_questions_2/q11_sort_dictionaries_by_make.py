def sort_dictionaries_by_make(dicts: list[dict]) -> list[dict]:
    return sorted(dicts, key=lambda item: item["make"])
