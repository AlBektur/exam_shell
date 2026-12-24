def echo_validator(text: str) -> bool:
    text = text.lower()

    text = list(text)
    text = [x for x in text if x.isalpha()]

    s = "".join(text)

    return s == s[::-1]

if __name__ == "__main__":
    print(echo_validator(""))
