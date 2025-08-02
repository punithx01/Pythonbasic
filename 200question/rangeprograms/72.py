#72. Write a program to calculate Amicable pairs. 
def sum(n):
    s=0
    for i in range(1,n//2+1,1):
        if(n%i==0):
            s=s+i
    return s
def amicable(n,m):
    a=sum(n)
    b=sum(m)
    if(a==m and b==n):
        print("it is amicable number :",m,n)
n=int(input("enter the number n :"))
m=int(input("enter the number m :"))
amicable(n,m)
