def valute (amount : float|int, rate : float|int, fee : int = 0):
    return (amount/rate)*(1-fee/100)

def valute_2(amount : float|int, rate : float|int, fee : int = 0):
    return amount/rate*(1-fee/100)
print(valute(1000, 42))
print(valute_2(50, 44.5, 10))