#63.  Write a Program to Find nth Pronic Number.
def pronic(n):
    for i in range(0,n,1):
        if(i*(i+1)==n):
            return(1)
n=int(input("enter the number :"))
def nth(n):
    num=0
    c=1
    while(c<n):
        num+=1
        if(pronic(num-1)):
            c+=1
    return num-1
print("the nth number of",n,"=",nth(n))
