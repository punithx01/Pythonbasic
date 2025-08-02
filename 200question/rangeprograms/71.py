#71. Write a program to find the smallest digit in a number. 
def largest(n):
    a=0
    l=0
    while(n>0):
        if(n%10>l):
            l=n%10
        n=n//10
    return(l)
def small(n):
    s=9
    if(n<0):
        a=n*-1
        s=-1*(largest(a))
    while(n>0):
        if(n%10<9):
            s=n%10
        if(n%10==0):
            s=0
            break
        n=n//10
    print(s)
n=int(input("enter the number :"))
small(n)
n= int(input("enter the number "))
largest(n)