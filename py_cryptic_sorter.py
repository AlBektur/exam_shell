def cryptic_sorter(strings: list[str]) -> list[str]:
    ll = len(strings)

    i = 0
    swap = False
    while (i < (ll - 1)):
        j = i + 1
        while (j < ll):
            if len(strings[i]) > len(strings[j]):
                swap = True
            elif len(strings[i]) == len(strings[j]):
                if strings[i].lower() > strings[j].lower():
                    swap = True
                elif strings[i].lower() == strings[j].lower():
                    vw_i = sum([1 for x in strings[i].lower() if x in "aeoui"])
                    vw_j = sum([1 for x in strings[j].lower() if x in "aeoui"])

                    if vw_i > vw_j:
                        swap = True

            if swap is True:
                temp = strings[i]
                strings[i] = strings[j]
                strings[j] = temp
                swap = False

            j = j + 1
        i = i + 1
    return strings

if __name__ == "__main__":
    res = cryptic_sorter([""])

    print(res)

