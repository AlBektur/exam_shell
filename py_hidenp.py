def hidenp(small: str, big: str) -> bool:

    i = 0
    index = 0

    
    for i in big:
        if index < len(small) and i == small[index]:
            index += 1

    return index == (len(small))


if __name__ == "__main__":
    print(hidenp("abc", "a1b2c3"))
