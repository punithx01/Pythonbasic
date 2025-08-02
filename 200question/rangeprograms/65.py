#65. Write a Program to Find nth Evil Number.
def binary(n):
    p=1
    o=0
    while(n>0):
        o=(n%2)*p+o
        p=p*10
        n=n//2
    return o
def evil(n):
    c=0
    o=binary(n)
    while(o>0):
        if(o%10==1):
            c+=1
        o=o//10
    if(c%2==0):
        return 1
n=int(input("enter the number: "))
def nth(n):
    num=0
    c=1
    while(c<n):
        num+=1
        if(evil(num)):
            c+=1
    return num
print("the nth number of",n,"=",nth(n))
