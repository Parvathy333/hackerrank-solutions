# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=list(map(int,input().split()))
l=sorted(b)
l.reverse()
for i in l:
    if i!=l[0]:
        print(i)
        break
