def pattern_tracker(text: str) -> int:
    pattern: str = "0123456789"
    n: int = 0
    i: int = 0

    while i < len(text):
        if i + 1 < len(text):
            if (text[i] in pattern and text[i + 1] in pattern and
                        int(text[i]) < int(text[i + 1])):
                n += 1
        i += 1

    return n


if __name__ == "__main__":
    res = pattern_tracker("112233")

    print(res)
