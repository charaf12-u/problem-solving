def get_sum(a,b):
    if b<a :
        c = b
        b = a
        a=c
    s = 0
    for i in range (a,b+1) :
        s+=i
    return s

print(get_sum(1, 0))
print(get_sum(1, 2))
print(get_sum(0, 1))
print(get_sum(1, 1))
print(get_sum(-1, 0))
print(get_sum(-1, 2))