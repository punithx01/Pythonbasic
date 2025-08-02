#57. Write a Program to find the nth Magic Number.
def sum(n):
    s=0
    while(n>0):
       s=n%10+s
       n=n//10
    return s
def magic(n):
    o=10
    while(o>9):
        o=sum(n)
        n=o
    if(o==1):
        return n
n=int(input("entre the number to find nth number: "))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(magic(num)):
            c+=1
    return num
print("the automorphic number of ",n,"th is :",nth(n))

        