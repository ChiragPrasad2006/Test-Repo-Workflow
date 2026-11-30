def filter_substrings(words: list[str], target: str) -> list[str]:
    contains_target = lambda word: target in word
    return list(filter(contains_target, words))
