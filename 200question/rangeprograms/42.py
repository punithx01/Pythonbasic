#42. Write a Program to Find out all Happy numbers present within a given
def cal(n):
    sum=0
    while(n>0):
        sum=(n%10)**2+sum
        n=n//10
    return sum
def happyn(n):
    n1=n
    while(n>6):
        n=cal(n)
    if(n==1):
        print(n1)
n42=int(input("enter the number to start from = "))
m42=int(input("enter the end number = "))
for i in range (n42,m42+1,1):
    happyn(i)