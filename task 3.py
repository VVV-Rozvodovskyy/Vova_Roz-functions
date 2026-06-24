def analyze_branches(goal, *data):
    suma = sum(data)
    good = 0
    for i in data:
        if i >= goal:
            good += 1
    return [suma, good]
print(analyze_branches(50000, 45000, 52000, 60000, 30000))