#40. Write a Program to Find out all Neon numbers present within a given range. 
def sum(n):
    sum=0
    while(n>0):
        sum=sum+n%10
        n=n//10
    return sum
def neon(n):
    if(sum(n*n)==n):
        print(n)
n40=int(input("enter the number to start from = "))
m40=int(input("enter the end number = "))
for i in range (n40,m40+1,1):
    neon(i)
