#43. Write a Program to Find out all Sunny numbers present within a given range. 
def sunny(n):
    n1=n+1
    if(n1%n1**0.5==0):#n=8 8+1
        print(n)
n43=int(input("enter the number to start from = "))
m43=int(input("enter the end number = "))
for i in range (n43,m43+1,1):
    sunny(i)