#50. Write a Program to Find nth Perfect Square Number.
def perfect(n):
    if(n**2%n**0.5==0):
        return(n)
n=int(input("enter the nth number :"))
def nth(n):
    c=0
    num=0
    while(c<n):
        num+=1
        if(perfect(num)):
            c+=1
    return num
print(nth(n))