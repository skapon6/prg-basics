def f(number):
    a,b = 0,1
    i = 0
    while i < number:
        a,b = b, a+b
        if number == a:
            return True
        i+=1
    return False



if __name__ == "__main__":
    print(f(5))
    print(f(4))
    print(f(21))
