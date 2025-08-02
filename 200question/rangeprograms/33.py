#33Write a program to find out all Armstrong numbers present within a given range.
def cal(n):
    c=0
    n1=n
    while(n>0):
        n=n//10
        c+=1 
    sum=0
    while(n1>0):
        sum=(n1%10)**c+sum
        n1=n1//10
    return sum
def armstrong(n):
    if(cal(n)==n):
        print(n)
n33=int(input("enter the number to start from = "))
m33=int(input("enter the end number = "))
for i in range (n33,m33+1,1):
    armstrong(i)