#36. Write a program to find out all Harshad numbers present within a given range.
def harshad(n):
    s=0
    n1=n
    while(n>0):
        s=s+(n%10)
        n=n//10
    if(n1%s==0):
        print(n1)
n36=int(input("enter the number to start from = "))
m36=int(input("enter the end number = "))
for i in range (n36,m36+1,1):
    harshad(i)
 