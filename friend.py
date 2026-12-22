def friend(x):
    l = []
    for i in x :
        if len(i) == 4 :
            l.append(i)
    return l
        
    
print(friend(["Ryan", "Kieran", "Jason", "Yous"]))
print(friend(["Peter", "Stephen", "Joe"]))