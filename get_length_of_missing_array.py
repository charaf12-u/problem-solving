def get_length_of_missing_array(array_of_arrays):
    if not array_of_arrays:
        return 0

    l = []
    l1 = []

    for i in array_of_arrays:
        if i is None or len(i) == 0:
            return 0
        l.append(len(i))

    l.sort()

    for i in range(l[0], l[-1] + 1):
        l1.append(i)

    for i in l1:
        if i not in l:
            return i

    return 0