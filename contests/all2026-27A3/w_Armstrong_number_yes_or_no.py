t = int(input())

for i in range(t):
    n = int(input())

    temp = n
    s = 0

    while temp > 0:
        d = temp % 10
        s += d ** 3
        temp //= 10

    if s == n:
        print("Yes")
    else:
        print("No")
