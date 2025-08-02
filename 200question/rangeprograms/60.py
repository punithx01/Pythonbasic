#60. Write a Program to Find nth Happy Number. 
def cal(n):
    s=0
    while(n>0):
        s=(n%10)**2+s
        n=n//10
    return(s)
def happyn(n):
    n1=n
    while(n>6):
        n=cal(n)
    if(n==1):
        return n1
n= int(input("enter the number to find nth number :"))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(happyn(num)):
            c+=1
    return num
print("the ",n," number is :",nth(n))


