def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n-1)

def comb(n, k):
    if k > n or k < 0:
        return 0
    return fact(n) // (fact(k) * fact(n - k))

print(comb(5,2))
