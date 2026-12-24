def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if from_base < 2 or to_base < 2:
        return "ERROR"
    base = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def f_base(from_base, number: str) -> int:
        out = {
            'result': 0,
            'is_valid': 'VALID'
        }
        for n in number:
            if n in base and base.index(n) < from_base:
                out['result'] = (out['result'] * from_base) + base.index(n)
            else:
                out['is_valid'] = "ERROR"
                break
        return out

    def t_base(n: int, to_base: int) -> str:
        res = []

        while (n > 0):
            res.append(base[int(n % to_base)])
            n //= to_base

        res = res[::-1]
        res = "".join(res)
        return res

    n = f_base(from_base, number)
    if n['is_valid'] == "VALID":
        return t_base(n['result'], to_base)
    else:
        return "ERROR"

if __name__ == "__main__":
    number = "F"
    from_base_len = 16
    to_base_len = 10

    res = number_base_converter(number, from_base_len, to_base_len)

    print(res)
