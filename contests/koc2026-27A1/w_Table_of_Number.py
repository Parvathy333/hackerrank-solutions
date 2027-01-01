# Enter your code here. Read input from STDIN. Print output to STDOUT
a,b=map(int,input().split())
for i in range(1,b+1):
    print(str(a)+" * "+str(i)+" = "+str(a*i))
