def fact(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def comb(n, k):
    if k > n or k < 0:
        return 0
    return fact(n) // (fact(k) * fact(n - k))

print(comb(5,2))
