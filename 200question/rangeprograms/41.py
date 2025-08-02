#41. Write a Program to Find out all Spy numbers present within a given range.
def sum(n):
    sum=0
    while(n>0):
        sum=sum+(n%10)
        n=n//10
    return sum
def product(n):
    p=1
    while(n>0):
        p=p*n%10
        n=n//10
    return p
def spy(n):
    if(product(n)==sum(n)):
        print(n)
n41=int(input("enter the number to start from = "))
m41=int(input("enter the end number = "))
for i in range (n41,m41+1,1):
    spy(i)