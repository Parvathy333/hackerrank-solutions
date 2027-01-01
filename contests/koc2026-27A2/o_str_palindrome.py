# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
c=0
for i in range(n):
    a=input()
    if(a==a[::-1]):
        for j in a:
            c+=1
print(c)
