# Enter your code here. Read input from STDIN. Print output to STDOUT
a=input()
u,l=0,0
for i in a:
    if i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        u+=1
    elif i in "abcdefghijklmnopqrstuvwxyz":
        l+=1
if(u>l):
    print(a.upper())
else:
    print(a.lower())
