raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]
new_salaries = list(map(lambda x: x.strip(), raw_salaries))
print(*new_salaries)