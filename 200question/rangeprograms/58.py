#58. Write a Program to Find nth Neon Number.
def sum(n):
    s=0
    while(n>0):
        s=n%10+s
        n=n//10
    return s
def neon(n):
    if(sum(n*n)==n):
        print(n)
        return n
n= int(input("enter the number :"))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(neon(num)):
            c+=1
    return num
print("the",n,"number is :",nth(n))
