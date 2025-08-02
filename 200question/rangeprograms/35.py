#35. Write a program to find out all Perfect numbers present within a given range
def perfect(n):
    sum=1
    for i in range (2,n,1):
        if(n%i==0):
            sum=sum+i
    if(sum==n and n>1):
        print(n)
n35=int(input("enter the number to start from = "))
m35=int(input("enter the end number = "))
for i in range (n35,m35+1,1):
    perfect(i)