# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
for i in range(a):
    n=int(input())
    l=[]
    for j in range(1,n+1):
        if(j%3==0 and j%5==0):
            l.append("fizzbuzz")
        elif(j%3==0):
            l.append("fizz")
        elif(j%5==0):
            l.append("buzz")
        else:
            l.append(str(j))
    print("".join(l))
