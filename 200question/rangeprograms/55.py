#55. Write a Program to Find nth Abundant Number.
def abundant(n):
    sum=1
    for i in range(2,n,1):
        if(n%i==0):
            sum=sum+i
    if(sum>n):
        return(n)
n=int(input("entre the number to find nth number: "))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(abundant(num)):
            c+=1
    return num
print("the abundant number of ",n,"th is :",nth(n))