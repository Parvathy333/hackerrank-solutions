
n = int(input())
a = list(map(int, input().split()))

ones = a.count(1)
m = -1
c = 0

for i in a:
    if i == 0:
        c += 1
    else:
        c -= 1

    m = max(m, c)

    if c < 0:
        c = 0

print(ones + m)
