# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    x,y=map(int,input().split())
    print(min(y,x-y))
