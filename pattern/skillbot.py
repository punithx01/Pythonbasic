def s(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            #s
            if((j==0 and i<n//2) or (j<=n//2 and i==0) or (i==n//2 and j<=n//2)or(j==n//2 and i>=n//2) or (j<=n//2 and i==n-1)):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        for j in range(0,n,1):
            #k
            if(j==0 or(i+j)==n//2 or i-j==n//2):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        for j in range(0,n,1):
            #i
            if((j>=n//4 and j<=3*n//4 and i==0)or j==n//2 or (j>=n//4 and j<=3*n//4 and i==n-1)):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        for j in range(0,n,1):
            #l
            if(j==0 or(i==n-1 and j<=n//2)):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        for j in range(0,n,1):
            #l
            if(j==0 or(i==n-1 and j<=n//2)):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        for j in range(n):
            #b
            if(i==0 or j==0 or j==n-1 or i==n-1 or i==n//2):
                print('*',end='')
            else:
                print(' ',end='')
        for j in range(0,n,1):
            #o
            if(j==0 or i==0 or j==n-1 or i==n-1):
                print('*',end='')
            else:
                print(' ',end='')
        for j in range(0,n,1):
            #u
            if((j==0 and i>=n//4)  or i==n-1 or (j==n-1 and i>=n//4)  ):

                print('*',end=' ')
            else:
                print(' ',end=' ')
        for j in range(0,n,1):
            #t
            if(i==0 or j==n//2):
                print('*',end='')
            else:
                print(' ',end='')
        print(end='\n')
                   
s(5)