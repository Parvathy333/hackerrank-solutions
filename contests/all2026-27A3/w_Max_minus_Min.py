# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    a,b,c=map(int,input().split())
    print(max(a,b,c)-min(a,b,c))
