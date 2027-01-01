# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    n=input().split()
    l=[]
    for i in n:
        c=len(i)
        l.append(str(c))
    print(" ".join(l))
