
def count(n):
    c=0
    while(n>0):
        c=c+1
        n=n//10
    return c 
def dectobin(n):
    b=0
    a=1
    s=0
    while(n>0):
        b=n%2
        s=b*a+s
        a=a*10
        n//=2
    return(s)
dectobin(3)
def binarytodec(n):
    ans=0
    a=2
    i=0
    while(n>0):
        if(n%2!=0):
            ans=2**i+ans
        n=n//10
        i+=1
    return ans
    print(ans)

def bintooct(n):
    s=0
    a=1
    while(n>0):
        s=s+ binarytodec(n%1000)*a
        a=a*10
        n//=1000
    print(s)
def octbin(n):
    s=0
    a=1
    while(n>0):
        s=s+dectobin(n%10)*a
        a=a*1000
        n=n//10
    print(s)
#n=int(input("enter the number :"))
#octbin(n)
def binhex(n):
    a=""
    g=0
    #o=[]
    #i=0
    while(n>0):
        h=binarytodec(n%10000)
        if(h>9):
            #o.append(chr(55+h))
            g=chr(55+h)
            #i=2
        else:
            #o.append(chr(48+h))
            g=chr(48+h)
            #i=1
        a=g+a
        n//=10000
    print(a)
#n=int(input("enter the number to chech the number :"))
#binhex(n) 
def hextobin(n):
    n1=n
    sum=0
    for i in range(len(n)):
        if(ord(n[i])>=65):
            g=ord(n[i])-55
            print(g)
        else:
            g=ord(n[i])-48
            print(g)
        sum=dectobin(g)+sum*10000
    print("the binary number ",n1,"is :", sum)
n=str(input("enter the number to chech the number :"))
hextobin(n)       

        
        