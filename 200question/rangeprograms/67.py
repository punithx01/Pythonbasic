#67. Write a program to find the Generic root of a number
def sum(n):
    s=0
    while(n>0):
        s=s+(n%10)
        n//=10
    return s
def generic(n):
    while(n>10):
        n=sum(n)
    if(n<=9):
        print(n)
n= int(input("enter the number :"))
generic(n)
