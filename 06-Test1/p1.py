import math

def f(tree_circumference):
    r =  tree_circumference / (2 * math.pi)
    if r*2 >=50:
        return True
    else:
        return False


if __name__ == "__main__":
    print(f(200))
    print(f(100))