with open("clothing.csv", "r") as file:
    lines = [i.strip().split(",") for i in file.readlines()][1:]
    result = []
    for line in lines:
        if float(line[-2] ) < 60 and int(line[-1]) < 40:
            result.append(line[1])
    print(result)
            
            