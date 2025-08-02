#30. Write a program to find out all palindrome numbers present within a given range. 
def revrese(n):
    n1=n
    rev=0
    while(n>0):
        rev=(n%10)+rev*10
        n=n//10
    return(rev)
def palindrome(n):
    if (revrese(n)==n):
        print(n)
n30=int(input("enter the number to start from = "))
m30=int(input("enter the end number = "))
for i in range (n30,m30+1,1):
    palindrome(i)
#------------------------------------------------------------------------------------------------------------------------

