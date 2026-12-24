def tower_builder(n_floors):
    l = []
    for j in range(0 , n_floors):
        s = ' ' * (n_floors - j - 1) + '*' * (2 * j + 1) + ' ' * (n_floors - j - 1)
        l.append(s)
    return l

print(tower_builder(5))