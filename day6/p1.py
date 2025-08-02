'''n=10
i=2
print(n&2**i)
if(~(n&2**i)):
    a=2**i
    print("r",n)
n=n+2**i'''
'''n=1
c=0
i=0
while(n>0):
    if(n%2==0):
        c+=1
    i+=1
    n=n//2
    #print(i)
print(c)'''
#print(n|1)
#print(100<<2)
#while(n>0):
#   if(n|)
#print(n)
#print(n)
#print(n|1)

'''def ch(n,i):
    for i in range(i):
        n=n>>1
    return n
print(ch(12,2))'''

def find(n):
    n1=n
    c=0
    if(n>1):
        c=1
        while(n>0):
            if(n%2==0):
                c=c*2
            n=n//2
    if(c==n1):
        print("yes ",n1)
    else:
        print("not")
n=int(input("enter the number :"))
find(n)