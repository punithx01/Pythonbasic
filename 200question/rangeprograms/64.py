#64. Write a Program to Find nth Trimorphic Number.
def count(n):
    c=0
    while(n>0):
        c+=1
        n=n//10
    return c
def trimorphic(n):
    c=count(n)
    if(n**3%10**c==n):
        return 1
n=int(input("enter the number :"))
def nth(n):
    num=0
    c=1
    while(c<n):
        num+=1
        if(trimorphic(num)):
            c+=1
    return num
print("the nth number of",n,"=",nth(n))