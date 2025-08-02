#54. Write a program to find the nth Hashed number. 
def hased(n):
    n1=n
    s=0
    while(n>0):
        s=s+n%10
        n//=10
    if(n1%s==0):
        return(n1)
n=int(input("entre the number to find nth number: "))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(hased(num)):
            c+=1
    return num
print("the hashad number of ",n,"th is :",nth(n))