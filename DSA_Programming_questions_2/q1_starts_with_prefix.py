def starts_with_prefix(s: str, prefix: str) -> bool:
    check_prefix = lambda text, start: text[:len(start)] == start
    return check_prefix(s, prefix)
