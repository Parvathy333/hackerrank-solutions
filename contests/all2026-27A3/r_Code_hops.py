# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    c,h=map(int,input().split())
    print(c//h+c%h)
