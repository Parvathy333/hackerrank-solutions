# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
n=list(map(int,input().split()))
c=0
for i in n:
    if i%2==0:
        c+=1
print(c)
