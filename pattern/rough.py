def g(n):
    for i in range(n):
        for j in range (n):
            if(i==0 or j==0 or (j>=n//4 and i==n//4) or (j==n//4 and i>n//4 and i<=3*n//4) or (i==3*n//4 and j>=n//4 and j<=n//2) or(j==n//2 and i<=3*n//4 and i>=n//2) or (i==n//2 and j>=n//2 and j<=3*n//4) or (i==n-1 and j<=3*n//4 ) or(j==3*n//4 and i>=n//2) or (j==n-1 and i>=n//4)):
                print('*',end=' ')
                print('',end='')
            else:
                print(' ',end=' ')
        print(end='\n')
g(17)