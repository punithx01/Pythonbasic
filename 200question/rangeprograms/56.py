# Write a program to find the nth automorphic number.
def count(n):
    c=0
    while(n):
        n//=10
        c+=1
    return c
def automorphic(n):
    c=count(n)
    if(n**2%10**c==n):
        return(n)
n=int(input("entre the number to find nth number: "))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(automorphic(num)):
            c+=1
    return num
print("the automorphic number of ",n,"th is :",nth(n))