def f(player1 ,player2):
    points1 = sum([i if i in range(1,11) else 10 for i in player1])
    points2 = sum([i if i in range(1,11) else 10 for i in player2])
    return points1 > points2
print(f("AJ972","AQT72"))
print(f("9532","K8"))