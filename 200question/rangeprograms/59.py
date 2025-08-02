#59. Write a Program to Find nth Spy Number. 
def sum(n):
    s=0
    while(n>0):
        s=n%10+s
        n//=10
    return s
def product(n):
    p=1
    while(n>0):
        p=p*(n%10)
        n//=10
    return p
def spy(n):
    if(product(n)==sum(n)):
        return n
n= int(input("enter the number to find nth number :"))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(spy(num)):
            c+=1
    return num
print("the ",n," number is :",nth(n))
