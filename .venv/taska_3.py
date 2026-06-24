def analyze_branches(goal : float, *data):
    count = 0
    for shops in data:
        if goal<shops:
            count += 1
    all_rev = sum(data)
    return [all_rev, count]
print(analyze_branches(50000, 40000, 30000, 20000, 55000, 60000, 70000))