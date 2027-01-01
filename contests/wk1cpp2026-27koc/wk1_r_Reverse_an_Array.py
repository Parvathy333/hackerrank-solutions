# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=list(map(int,input().split()))
print(*b[::-1])
