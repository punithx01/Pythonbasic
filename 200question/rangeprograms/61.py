#61. Write a Program to Find nth Sunny Number. 
def sunny(n):
    if((n+1)%(n+1)**0.5==0):
        return n
n=int(input("enter the number :"))
def nth(n):
    num=0
    c=0
    while(c<n):
        num+=1
        if(sunny(num)):
            c+=1
    return num
print("the nth number of",n,"=",nth(n))
