def get_genre():
    result = {}
    with open("books.csv", "r") as file:
        lines = file.readlines()[1:]
        genre = [line.split(",")[2] for line in lines if line]
        name = [line.strip().split(",")[0] for line in lines if line]
        for n,g in zip(name, genre):
            result[n] = g
            
    return result

books = get_genre()
print(books)

def get_fantasy():
    r = [k for k,v in books.items() if v =="Fantasy"]
    print(r)
    with open("books_fantasy.txt","w") as file:
        for i in r:
            file.write(f"{i}\n")
        
get_fantasy()

