def string_sculptor(text: str) -> str:
    flag = False

    text = list(text)
    for i, char in enumerate(text):
        if char.isalpha():
            if flag is False:
                text[i] = text[i].lower()
                flag = True
            elif flag is True:
                text[i] = text[i].upper()
                flag = False
    return "".join(text)

if __name__ == "__main__":
    print(string_sculptor(""))
