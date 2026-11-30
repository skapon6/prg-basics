def f(product_code : str):
    code = list(map(int,product_code))
    s = sum(code[i] for i in range(0,3))
    return s % 7 == code[-1]


if __name__ == "__main__":
    print(f("1082"))
    print(f("2035"))
    print(f("1114"))
    print(f("7071"))
    print(f("9996"))