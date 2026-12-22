import sys

def bracket_validator(s: str) -> bool:
    brackets = "({[]})"

    s = list(s)
    for index, key in enumerate(s):
        if key == '{' and '}' in s:
            s.remove('{')
            s.remove('}')
    
        if key == '{' and ']' in s:
            s.remove('[')
            s.remove(']')
        if key == '(' and ')' in s:
            s.remove('(')
            s.remove(')')

    for i in s:
        if i in brackets:
            return False
    return (True)


if __name__ == "__main__":
    print(bracket_validator(sys.argv[1]))

