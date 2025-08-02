def one(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if(i+j==n//2 and i<=n//4 or j==n//2 or (i==n-1 and j<=3*n//4 and j>=n//4)):

                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    print("-------------------------------------------------------")
one(7)
#-------------------------------------------------------------------------
def two(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if(i==0 or( j==n-1and i<=n//2 )or( i==n//2)  or (j==0 and i>=n//2) or i==n-1):

                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    print("-------------------------------------------------------")
two(7)
#-----------------------------------------------------------------------------
def three(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if(i==0 or( j==n-1)or( i==n//2)  or i==n-1):

                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    print("-------------------------------------------------------")
three(7)
#--------------------------------------------------------------------------------
def four(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if(j==0 and i<=3*n//4 or (i==3*n//4 and j<=3*n//4) or (j==n//2 and i<=n-1 and i>=n//2)):

                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    print("-------------------------------------------------------")
four(7)
#----------------------------------------------------------------------------
def n5(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if((j==0 and i<n//2) or (j<=n//2 and i==0) or (i==n//2 and j<=n//2)or(j==n//2 and i>=n//2) or (j<=n//2 and i==n-1)):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    print("-------------------------------------------------------")
n5(7)
def n6(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if(  j==0 or i==0 and j<=n//2 or(i==n//2 and j<=n//2)or(j==n//2 and i>=n//2) or (j<=n//2 and i==n-1)):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    
    print("-------------------------------------------------------")
n6(7)
#--------------------------------------------------------------------------
def n7(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if( (i==0  and j>=n//4 )or i+j>=n-1 and j==n-1):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    
    print("-------------------------------------------------------")
n7(7)
#--------------------------------------------------------------------------
def n8(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if( i==0 or j==n-1 or i==n-1 or j==0 or i==n//2):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    
    print("-------------------------------------------------------")
n8(7)
#-------------------------------------------------------------------------------
def n9(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if( (i==0 or j==n-1  or i==n-1 or j==n//4 and i<n//2 or i==n//2) and j>=n//4):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    
    print("-------------------------------------------------------")
n9(7)
#-------------------------------------------------------------------------------
def n10(n):
    for i in range(0,n,1):
        for j in range(0,n,1):
            if((i==0 or j==n-1  or i==n-1 or j==n//4 )and j>=n//4  or j==0):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print(end='\n')
    
    print("-------------------------------------------------------")
n10(7)