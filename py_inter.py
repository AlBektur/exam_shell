def inter(s1: str, s2: str) -> str:
    res = []

    def check_dup(char, index) -> bool:
        i = 0
        while i < index:
            if char == s1[i]:
                return True
            i += 1
        return False
    
    for index, value in enumerate(s1):
        if value in s2 and check_dup(value, index) == False:
            res.append(value)

    res = "".join(res)
    return str(res)

if __name__ == "__main__":
    inter("", "abc")
