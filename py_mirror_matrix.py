def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    res = []
    for row in matrix:
        res.append(row[::-1])

    return res


if __name__ == "__main__":
    print(mirror_matrix([[1,2,3]]))
