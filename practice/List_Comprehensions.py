if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    result=[[i,j,k]  for i in range(x+1) for j in range(y+1) for k in range(z+1)]
ans=[]
for i  in range(len(result)):
    if result[i][0]+result[i][1]+result[i][2] != n:
        ans.append(result[i])
print(ans)
