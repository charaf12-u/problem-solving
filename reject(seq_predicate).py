def reject(seq, predicate): 
    l = []
    for i in seq :
        if not predicate(i):
            l.append(i)
    return l

print(reject([1, 2, 3, 4, 5, 6], lambda x: x % 2 == 0))