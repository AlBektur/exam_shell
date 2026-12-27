def string_permutation_checker(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False

    s2_temp = list(s2)
    for i in s1:
        if i not in s2_temp:
            return False
        s2_temp.remove(i)
    return True

if __name__ == "__main__":
    print(string_permutation_checker("a gentleman","elegant man"))
