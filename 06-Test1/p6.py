def f(student1 : str, student2:str):
    s1 = list(map(int, student1.split(",")))
    s2 = list(map(int, student2.split(",")))

    sr1 = sum(s1) / len(s1)
    sr2 = sum(s2) / len(s2)


    if sr1 > sr2:
        return 1
    if sr2 > sr1:
        return 2

    return 0


if __name__ == "__main__":
    print(f("3,4,5", "4,3"))
    print(f("3,4,5", "5,5,4,5"))
    print(f("3,4,5,4", "4,4"))