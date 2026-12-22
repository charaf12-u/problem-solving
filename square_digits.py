def square_digits(num):
    n = str(num)
    a = ""
    for i in n :
        a += str(int(i)**2)
    return int(a)
print(square_digits(919))