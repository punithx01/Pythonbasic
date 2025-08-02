#51 Write a Program to Find nth Armstrong Number. 
def count(n):
    c=0
    while(n>0):
        n//=10
        c+=1
    return c
def armstrong(n):
    c=count(n)
    n1=n
    sum=0
    while(n>0):
        sum=(n%10)**c+sum
        n//=10
    if(sum==n1):
        return(n1)
n=int(input("enter the number :"))
def nth(n):
    c=0
    num=0
    while(c<n):
        num+=1
        if(armstrong(num)):
            c+=1
        
    return(num)
print(nth(n))

