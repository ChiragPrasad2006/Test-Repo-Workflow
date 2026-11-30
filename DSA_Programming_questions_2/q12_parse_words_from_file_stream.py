def parse_words_from_file_stream(file_content: str) -> list[str]:
    words = []

    for line in file_content.splitlines():
        word = line.strip()
        if word:
            words.append(word)

    return words
