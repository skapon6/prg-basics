with open("files.txt", "r") as file :
    
    r = [line.strip() for line in file if len(line.strip().split(".")[1]) == 4]
    for i in r:
        print(i)