

data = [
    {"nick": "Shadow", "scores": [100, 100]},
    {"nick": "Viper", "scores": [40, 50, 60, 50]},
    {"nick": "Ghost", "scores": [30, 40, 35]}
]

def f(data : list[dict], min_rounds):
    p = [(player["nick"], sum(player["scores"])/len(player["scores"])) for player in data if len(player["scores"]) >= min_rounds]
    if p:
        return max(p, key= lambda x:x[1])[0]
    return ""

print(f(data, 3))# "Viper"
f(data, 5) # ""
