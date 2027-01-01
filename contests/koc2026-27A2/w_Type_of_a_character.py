# Enter your code here. Read input from STDIN. Print output to STDOUT
a=input()
if(a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    print("uppercase")
elif(a in "abcdefghijklmnopqrstuvwxyz"):
    print("lowercase")
elif(a in "0123456789"):
    print("digit")
else:
    print("special")
