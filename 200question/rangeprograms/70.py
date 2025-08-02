#70. Write a program to find the largest digit in a number.
def small(n):
    s=9    
    while(n>0):
        if(n%10<9):
            s=n%10
        if(n%10==0):
            s=0
            break
        n=n//10
    return(s)
def largest(n):
    a=0
    l=0
    if(n<0):
        a=-1*n
        l=-1*(small(a))
    while(n>0):
        if(n%10>l):
            l=n%10
        n=n//10
    print("largest:",l)
n= int(input("enter the number "))
largest(n)

