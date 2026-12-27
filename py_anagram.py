def anagram(s1: str, s2: str) -> bool:

    s1 = [x.lower() for x in s1 if x.isalpha()]
    s2 = [x.lower() for x in s2 if x.isalpha()]

    s1_temp = s1.copy()
    s2_temp = s2.copy()

  
    for v in s1:
        if v in s2_temp:
            s1_temp.remove(v)
            s2_temp.remove(v)

    if len(s1_temp) > 0 or len(s2_temp) > 0:
        return False
    return True

if __name__ == "__main__":
    print(anagram("Triangle", "Integral"))


