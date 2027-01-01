# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=list(map(int,input().split()))
l=a[-1]
for i in range(n-1,0,-1):
    a[i]=a[i-1]
a[0]=l
print(*a)
