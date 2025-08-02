#34. Write a program to find out all Strong numbers present within a given range. 
def fact(n):
    f=1
    for i in range (1,n+1,1 ):
        f=f*i
    return f
def strong(n):
    n1=n
    sum=0
    while(n>0):
        sum=fact(n%10)+sum
        n//=10
    if(n1==sum):
        print(n1)
n34=int(input("enter the number to start from = "))
m34=int(input("enter the end number = "))
for i in range (n34,m34+1,1):
    strong(i)
        
    