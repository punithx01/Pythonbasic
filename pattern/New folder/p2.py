def p1(n):
    for i in range(n):
        for j in range(n):
            if(i-j>=0):
                print((i*(i+1)//2)+1+j,end=' ')
            else:
                print(' ',end=' ') 
        print()
p1(5)
def p2(n):
    for i in range(n):
        for j in range(n):
            if(i-j>=0):
                print('*',end=' ')
            else:
                print(' ',end=' ') 
        print()
p2(5)
def p3(n):
    for i in range(n):
        for j in range(n):
            if(i+j>=n-1):
                print('*',end=' ')
            else:
                print(' ',end=' ') 
        print()
p3(5)
def p4(n):
    for i in range(n):
        for j in range(n):
            if(i+j<=n-1):
                print('*',end=' ')
            else:
                print(' ',end=' ') 
        print()
p4(5)
def p5(n):
    for i in range(n):
        for j in range(n):
            if(i-j<=0):
                print('*',end=' ')
            else:
                print(' ',end=' ') 
        print()
    print('\n')
p5(5)
def p6(n):
    for i in range(n):
        for j in range(n):
            if(i+j==n//2 or i-j== -n//2 and j==n//2 or i-j==3*(n)//2 or i-j==(n//2)-1):
                print('*',end=' ')
            else:
                print(' ',end=' ') 
        print()
    print('\n')
p6(6)


