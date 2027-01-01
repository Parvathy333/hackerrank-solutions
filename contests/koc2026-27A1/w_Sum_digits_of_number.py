# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
s,n=0,0
while(a):
    n=a%10
    s=s+n
    a=a//10
print(s)
