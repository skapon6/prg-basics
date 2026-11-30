def f(size1 : str, size2 : str):
    t = {
        "S":0,
        "M":1,
        "L":2
    }

    if t[size1] > t[size2]:
        return 1
    if t[size2] > t[size1]:
        return 2

    return 0



if __name__ == "__main__":
    print(f("L", "S"))
    print(f("M","L"))
    print(f("S","S"))