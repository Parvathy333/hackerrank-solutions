
m, n = map(int, input().split())

a = input().split()
b = input().split()

d = {}

for i in a:
    d[i] = d.get(i, 0) + 1

for i in b:
    if d.get(i, 0) > 0:
        d[i] -= 1
    else:
        print("No")
        break
else:
    print("Yes")
