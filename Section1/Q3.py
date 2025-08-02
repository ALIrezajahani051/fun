def IsPrime(num):
    rad_num = num ** (0.5)
    if num == 1:
        return False
    if num == 2:
        return True
    for i in range(2, int(rad_num) + 1):
        if num % i == 0:
            return False
    return True


num = 7
print(IsPrime(num))
