# Enter your code here. Read input from STDIN. Print output to STDOUT
a=input()
for i in a:
    if i not in "aeiouAEIOU":
        print(i,end="")
