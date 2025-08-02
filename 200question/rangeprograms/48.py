#48. Write a program to Find the nth palindrome number.  
def revrese(n):
    n1=n
    rev=0
    while(n>0):
        rev=(n%10)+rev*10
        n=n//10
    return(rev)
def palindrome(n):
    if (revrese(n)==n):
        return(n)
def nth(n):
    c=0
    num=0
    while(c<n):
        num+=1
        if(palindrome(num)):
            c+=1
    return num
n=int(input("enter the number to find the nth palindrome:"))
print("the ",n,"th palindrome is :",nth(n))
