#n=int(input("enter the number :"))
print("Q1--------------------------")
n=5
def p1(n):
    for i in range(n):
        for j in range (n):
            if( j-i<=0):
            #if(i//2+j>=n//2 and i//2<=n//2 and i//2-j>-(n//2)):
                print('*',end='')
                        
            else:
                print(' ',end='')
        print(end='\n')
p1(n)
print("Q2--------------------------")
def p2(n):
    for i in range(n):
        for j in range (n):
            if(j==n-1 or i+j>=n-1):
                print('*',end='')       
            else:
                print(' ',end='')
        print(end='\n')
p2(n)
print("Q3--------------------------")
def p3(n):
    for i in range(n):
        for j in range (n):
            if(j==0 or i-j==0 or j==n-1 or i+j==n-1):
                print('*',end=' ')       
            else:
                print(' ',end=' ')
        print(end='\n')
p3(n)
def p4(n):
    for i in range(n):
        for j in range (n):
            if(i==n//2 or( i-j==-(n//2)and(j>=(3*n)//4)) or (i+j==((3*n)//2)-1 and (j>=(3*n)//4))  ):
                print('*',end=' ')       
            else:
                print(' ',end=' ')
        print(end='\n')
p4(7)