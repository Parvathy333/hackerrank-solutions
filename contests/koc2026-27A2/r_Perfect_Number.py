# Enter your code here. Read input from STDIN. Print output to STDOUT

s=0
a=int(input())
for i in range(1,a):
    if(a%i==0):
        s=s+i
if(a==s):
    print("Yes")
else:
    print("No")
