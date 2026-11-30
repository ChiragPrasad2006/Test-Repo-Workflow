def count_elements_above_threshold(nums: list[int], threshold: int) -> int:
    count = 0

    for number in nums:
        if number > threshold:
            count += 1

    return count
