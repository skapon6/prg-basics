

# path = input("File name: ")
path = "books.csv"



with open(path, "r") as file:
    lines = file.readlines()
    print(len(lines))
    chr = sum(map(len, lines))
    print(lines)
    words = sum([len(line.strip().split(" ")) for line in lines])
    print(words)

