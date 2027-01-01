# Enter your code here. Read input from STDIN. Print output to STDOUT
c1,c2=0,0
a,b=map(int,input().split())
if(a%2==0):
    c1=a
else:
    c2=a
if(b%2==0):
    c1=b
else:
    c2=b
print(c1)
print(c2)
