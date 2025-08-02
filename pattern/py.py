def g(n):
    for i in range(n//2):
        for j in range (n):
            if(i+j>n//2 and i<=n//2 and i-j>=-n//2):
            #if(i//2+j>=n//2 and i//2<=n//2 and i//2-j>-(n//2)):
                print('*',end='')
                        
            else:
                print(' ',end='')
        print(end='\n')
g(16)