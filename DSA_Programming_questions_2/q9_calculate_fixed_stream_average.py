def calculate_fixed_stream_average(inputs: list[int], size: int) -> float:
    count = min(size, len(inputs))

    if count == 0:
        return 0.0

    total = 0

    for index in range(count):
        total += inputs[index]

    return total / count
