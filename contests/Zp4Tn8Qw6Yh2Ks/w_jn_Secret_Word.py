# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    n=input()
    c=0
    for i in n:
        if (i in "AEIOUaeiou"):
            c+=1
    print(c)
