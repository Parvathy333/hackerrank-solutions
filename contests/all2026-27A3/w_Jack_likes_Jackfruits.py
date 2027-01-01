# Enter your code here. Read input from STDIN. Print output to STDOUT
k,n,j=map(int,input().split())
a=k*j*(j+1)//2
print(max(0,a-n))
