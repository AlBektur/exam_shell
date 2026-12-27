def whisper_cipher(text: str, shift: int) -> str:
    alpha = "abcdefghijklmnopqrstuvwxyz"

    res = []
    text = list(text)

    for i in text:
        if i.isalpha():
            if i.islower():
                res.append(alpha[(alpha.index(i) + shift) % 26])
            elif i.isupper():
                res.append(alpha[(alpha.index(i.lower()) + shift) % 26].upper())
        else:
            res.append(i)

    return "".join(res)

if __name__ == "__main__":
    print(whisper_cipher("abc", -3))
