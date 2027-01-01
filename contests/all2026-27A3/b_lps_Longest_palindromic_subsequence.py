# Enter your code here. Read input from STDIN. Print output to STDOUT
a=input()
b=sorted(a)
c=b[-1]
c1=a.count(c)
for i in range(c1):
    print(c,end="")
