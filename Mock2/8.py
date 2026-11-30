def f(s : str):
    stack = []
    calc = 0
    OPERANDS = ["-", "+"]
    for i in s:
        if not i:
            continue
        if i in OPERANDS:
            if i == "+":
                for j in range(len(stack)):
                    calc +=stack[j]
                    stack.pop(j)
                    
            if j == "-":
                for j in range(len(stack)):
                    calc-=stack[j]
                    stack.pop(j)
        
        stack.append(i)


if __name__ == "__main__":
    # 1. Podstawowe dodawanie i odejmowanie
    print(f("2 3 +"))                 # Oczekiwany wynik: 5
    print(f("10 4 -"))                # Oczekiwany wynik: 6
    print(f("4 10 -"))                # Oczekiwany wynik: -6 (testuje kolejność odejmowania)

    # 2. Przykłady z arkusza egzaminacyjnego
    print(f("2 6 + 4 5 - +"))         # Oczekiwany wynik: 7
    print(f("11 7 + 15 - 14 +"))      # Oczekiwany wynik: 17

    # 3. Głębszy stos (kilka liczb włożonych naraz przed pierwszym operatorem)
    print(f("10 20 30 + -"))          # 10 - (20 + 30) -> Oczekiwany wynik: -40
    print(f("10 20 30 - +"))          # 10 + (20 - 30) -> Oczekiwany wynik: 0
    print(f("100 50 20 10 - - -"))    # 100 - (50 - (20 - 10)) -> Oczekiwany wynik: 60

    # 4. Zera i liczby wielocyfrowe
    print(f("0 0 +"))                 # Oczekiwany wynik: 0
    print(f("0 15 -"))                # Oczekiwany wynik: -15
    print(f("125 75 + 200 -"))        # Oczekiwany wynik: 0
