# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
i = set(list(map(int, input().split())))

b = int(input())
j = set(list(map(int, input().split())))

print(len(i.intersection(j)))
