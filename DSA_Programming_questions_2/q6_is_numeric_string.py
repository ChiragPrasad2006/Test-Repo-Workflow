def is_numeric_string(s: str) -> bool:
    check_number = lambda text: (
        text.isdigit()
        or (
            len(text) > 1
            and text[0] in "+-"
            and text[1:].isdigit()
        )
    )
    return check_number(s)
