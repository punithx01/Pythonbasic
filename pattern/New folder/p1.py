def p1(n):
    for i in range (n):
        for j in range((n//2)+1):
            if(i-j>=0 and i+j<=n-1):
                print('*',end='')
            else:
                print(' ',end='')
        print(end='\n')
#p1(7)
def p2(n):
    for i in range(n):
        for j in range (n//2 ,n):
            if(i-j<=0 and i+j>=n-1):
                print('*',end='')
            else:
                print(' ',end='')
        print(end='\n')
#p2(7)
def p3(n):
    for i in range (n):
        for j in range((n//2)+1):
            if(i-j>=0 and i+j<=n-1):
                print((3-j),end='')
        print(end='\n')
#p3(7)
def p4(n):
    for i in range (n):
        for j in range((n//2)+1):
            if(i-j>=0 and i+j<=n-1):
                o= 3-i if(i<=3)else i-3
                print(o,end='')
            else:
                print(' ',end='')
        print(end='\n')
#p4(7)
def p5(n):
    for i in range(n):
        for j in range(i+1):
            if(i-j>=0):
                print('*',end='')
            else:
                print('.',end='')
        print(end='\n')
    print(end='\n')
p5(7)
def p6(n):
    for i in range(n):
        for j in range(,n-i):
            #if(i-j<=0):
            print('*',end='')
            #else:
             #   print('.',end='')
        print(end='\n')
    print(end='\n')
p6(7)
def p7(n):
    for i in range(n):
        j=1
        for j in range(n):
            if( i+j>=n-1 ):
                 print('*',end='')
            else:
                print('.',end='')
        print(end='\n')
    print(end='\n')
p7(7)
def p8(n):
    for i in range(n):
        for j in range(n):
            if( i+j<=n-1 ):
                 print('*',end='')
            else:
                print('.',end='')
        print(end='\n')
    print(end='\n')
p8(7)
                



            
                        
