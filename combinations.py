def comb(n, k):
    if k > n or k < 0:
        return 0
    result = 1
    for i in range(1, k+1):
        result = result * (n - i + 1) // i
    return result

print(comb(5,2))
