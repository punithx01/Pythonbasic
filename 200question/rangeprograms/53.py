#53. Write a program to find the nth perfect number.
def perfect(n):
    n1=n
    s=0
    for i in range(1,n,1):
        if(n%i==0):
            s=s+i
    if(n1==s):
        return(n1)
n=int(input("entre the number to find nth number: "))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(perfect(num)):
            c+=1
    return num
print("the perfect number of ",n,"th is :",nth(n))