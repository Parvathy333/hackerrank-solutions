# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=list(map(int,input().split()))
p,f=0,0
for i in a:
    if i>=40:
        p+=1
    else:
        f+=1
print(p,f)
