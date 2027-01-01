# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    m,n=map(int,input().split())
    print(m*n-1)
