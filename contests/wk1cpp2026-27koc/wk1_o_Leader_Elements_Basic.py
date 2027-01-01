# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=list(map(int,input().split()))
l=[]
m=a[-1]
l.append(m)
while a:
    x=a.pop()
    if x>m:
        l.append(x)
        m=x
l.reverse()
print(*l)
