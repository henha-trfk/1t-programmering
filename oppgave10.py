"""
Sum av 2-potenser
Målet med dette programmet er å finne summen s av n-1 tall på formen 2^i
"""
def f(x):
    return 2 ** x

n = 5
s = 0

for i in range(n):
    s = s + f(i)

print(s)

