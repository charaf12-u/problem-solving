def get_length_of_missing_array(array_of_arrays):
    l = []
    l1 = []
    for i in array_of_arrays :
        l.append(len(i))
    l.sort()
    for i in range(l[0] , l[-1]) :
        l1.append(i)
    
    for i in l1 :
        if i not in l :
            return i
            break
        
    
    
print(get_length_of_missing_array([[1, 2], [4, 5, 1, 1], [1], [5, 6, 7, 8, 9]]))