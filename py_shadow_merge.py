def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    res = list1 + list2

    i = 0

    while i < (len(res) - 1):
        j = i + 1
        while j < len(res):
            if res[j] < res[j - 1]:
                temp = res[j]
                res[j] = res[j - 1]
                res[j - 1] = temp
            j += 1

        i += 1
    return res

if __name__ == "__main__":
    print(shadow_merge([1,1,2], [1,3,3]))
