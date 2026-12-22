def filter_list(l):
    listN = []
    for i in l :
        if isinstance(i,int) or isinstance(i,float) :
            listN.append(i)
    return listN
    
print(filter_list([1,2,'a','b']))
print(filter_list([1,'a','b',0,15]))
print(filter_list([1,2,'aasf','1','123',123]))