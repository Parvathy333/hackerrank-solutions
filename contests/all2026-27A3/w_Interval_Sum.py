# Enter your code here. Read input from STDIN. Print output to STDOUT
a,b=map(int,input().split())
s=0
for i in range(a,b+1):
    s=s+i
print(s)
