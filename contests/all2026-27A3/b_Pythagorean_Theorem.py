
from math import gcd, isqrt

n = int(input())
count = 0

for m in range(2, isqrt(n) + 1):
    for k in range(1, m):
        if (m - k) % 2 == 1 and gcd(m, k) == 1:
            a = m*m - k*k
            b = 2*m*k
            c = m*m + k*k

            if c <= n:
                count += n // c

print(count)
