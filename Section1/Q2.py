def findMaxRepeat(arr):
    seted = set(arr)
    max_sofar = 0
    max_num = None
    for i in seted:
        if max_sofar < arr.count(i):
            max_sofar = arr.count(i)
            max_num = i

    return max_num


arr = [4, 3, 3, 3, 2, 2, 1]

res = findMaxRepeat(arr)
print(res)
