# Write a Program to Find out all the Disarium numbers present within a given range.
def count(n):
    c=0
    while(n>0):
        c=c+1
        n=n//10
    return c
def disarium(n):
    c=count(n)
    a=0
    n1=n
    s=0
    while(n>0):
        s=s+(n%10)**c
        c-=1
        n=n//10
    if(s==n1):
        print(n1)
n44=int(input("enter the number to start from = "))
m44=int(input("enter the end number = "))
for i in range (n44,m44+1,1):
    disarium(i)
        



