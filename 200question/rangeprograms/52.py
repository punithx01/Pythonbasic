#52.  Write a program to find the nth strong number. 
def fact(n):
    s=1
    for i in range(1,n+1,1):
        s=s*i
    return(s)
def strong(n):
    s=0
    n1=n
    while(n>0):
        s=s+fact(n%10)
        n=n//10
    if(n1==s):
        return(n1)
n=int(input("entre the number to find nth number: "))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(strong(num)):
            c+=1
    return num
print("the strong number of ",n,"th is :",nth(n))
