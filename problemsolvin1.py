def are_you_playing_banjo(name):
    if "r" == name[0] or "R" == name[0] :
        return name + " plays banjo"
    return name + " does not play banjo"

print(are_you_playing_banjo("charaf"))
print(are_you_playing_banjo("radia"))