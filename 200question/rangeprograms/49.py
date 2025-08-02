#49. Write a program to Find the nth palindrome number. 
def prime(n):
    n1=n
    c=1
    for i in range(2,n,1):
        if(n%i==0):
            c+=1
    if(c==1 and n>1):
        return n
n=int(input("enter the nth number : "))
def nth(n):
    c=0
    num=0
    while(c<n):
        num+=1
        if(prime(num)):
            c+=1
    return num
print("the",n,"th prime number is :",nth(n))