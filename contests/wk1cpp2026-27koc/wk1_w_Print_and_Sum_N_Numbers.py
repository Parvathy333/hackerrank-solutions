# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=list(map(int,input().split()))
s=0
for i in b:
    s=s+i
print(s)
