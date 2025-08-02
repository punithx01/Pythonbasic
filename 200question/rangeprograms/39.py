#39. Write a Program to Find out all Magic numbers present within a given range. 
def sum(n):
    s=0
    while(n>0):
       s=n%10+s
       n=n//10
    return s
def magic(n):
    o=10
    n1=n
    while(o>9):
        o=sum(n)
        n=o
    if(o==1):
        print(n1)
n39=int(input("enter the number to start from = "))
m39=int(input("enter the end number = "))
for i in range (n39,m39+1,1):
    magic(i)
