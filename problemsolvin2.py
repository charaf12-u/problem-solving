def narcissistic( value ):
    strvalue = str(value)
    number = 0
    for i in strvalue :
        number += int(i)**len(strvalue)
    if number == value :
        return True
    else :
        return False

print(narcissistic(153))
print(narcissistic(1652))