#62. Write a Program to Find nth Disarium Number.
def count(n):
    c=0
    while(n):
        n//=10
        c+=1
    return c
def Disarium(n):
    n1=n
    c=count(n)
    s=0
    while(c>0):
        s=s+(n%10)**c
        c-=1
        n=n//10
    if(s==n1):
        return(s)
n=int(input("enter the number :"))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(Disarium(num)):
            c+=1
    return num
print("the nth number of",n,"=",nth(n))


