# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    b=input()
    if(b==b[::-1]):
        print("Yes")
    else:
        print("No")
