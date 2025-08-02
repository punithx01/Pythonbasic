def box(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if(i==0 or j==0 or j==n-1 or i==n//2):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='')

box(7)