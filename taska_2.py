def USD_to_UAH(amount: float, rate: float,fee_pers = 0 ):
    result = amount * rate * (1-(fee_pers/100))
    return result

def UAH_to_USD(amount: float, rate: float,fee_pers= 0) :
    result = amount / rate * (1-(fee_pers/100))
    return result
print(UAH_to_USD(1000, 44.55))
print(USD_to_UAH(50, 44.55, 10))