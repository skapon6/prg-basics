def f(n):
    r = ""
    if n == 0:
        return ""
    for i in range(n+1):
        r+=str(i)
    return r


if __name__ == "__main__":
    print(f(11))
    print(f(4))
    print(f(0))
    print(f(12))