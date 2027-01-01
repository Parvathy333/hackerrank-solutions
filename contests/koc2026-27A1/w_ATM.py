# Enter your code here. Read input from STDIN. Print output to STDOUT
a, b = map(float, input().split())
a = int(a)

if a % 5 == 0 and a + 0.50 <= b:
    print(f"{b - a - 0.50:.2f}")
else:
    print(f"{b:.2f}")
