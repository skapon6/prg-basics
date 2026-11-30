def f(arr : list):
    d = {i:arr.count(i) for i in arr}
    for k,v in d.items():
        if v == 1:
            return k
            
        
        
    
    pass

print(f([7,7,7,7,7,7,7,7,5]))