def contrast_key_values(dict1: dict, dict2: dict) -> dict[str, list[str]]:
    result = {"identical": [], "divergent": []}

    for key in dict1:
        if key in dict2:
            if dict1[key] == dict2[key]:
                result["identical"].append(
                    f"Key {key} matched with value {dict1[key]} in both"
                )
            else:
                result["divergent"].append(
                    f"Key {key} has value {dict1[key]} in dict1 but {dict2[key]} in dict2"
                )

    return result
