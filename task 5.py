transfers = [50,1500,3200,15,25000,400,31000]
new = list(filter(lambda x: x > 10000 or x < 100, transfers))
print(*new)