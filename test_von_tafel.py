def mystery(n):
    if n < 0:
        raise ValueError("Error")
    result = 1
    for j in range(2, n + 1):
        result *= j
    return result

for i in range(1, 15):
    print('input i: ', i ,'-', mystery(i))