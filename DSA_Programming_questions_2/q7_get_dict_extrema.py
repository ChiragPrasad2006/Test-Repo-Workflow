def get_dict_extrema(d: dict[str, int]) -> tuple[int, int] | None:
    smallest = None
    largest = None

    for value in d.values():
        if smallest is None or value < smallest:
            smallest = value
        if largest is None or value > largest:
            largest = value

    if smallest is None:
        return None

    return smallest, largest
