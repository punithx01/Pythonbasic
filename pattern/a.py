'''def g(n):
    for i in range(n):
        for j in range (n):
            if( i//2+j==n//2 or i//2-j==-(n//2) or (i//2+j==n//2 and i//2-j==-(n//2)and i//2==n//4 )):
                print('*',end='')
                        
            else:
                print(' ',end='')
        print(end='\n')
g(17)'''

m=[[8,1,2,],[3,4,5],[6,7,5]]
r=3
c=3
ex=[]
for i in range(r):
    ex.append([0]*c)
for i in range(r):
    for j in range(c):
        ex[i][j]=m[j][i]
print(ex)
sum=0
for i in range(r):
    sum=sum+m[i][i]
print(sum)
