#73. Write a program to find the 2nd largest digit in a given number. 
def smallest(n):
    s=9
    while(n>0):
        if(n%10<s):
            s=n%10
        n//=10
    return s
def largest(n):
    l1=0
    if(n<0):
        a=-1*n
        l1=-1*(smallest(a))
    while(n>0):
        if(l1<n%10):
            l1=n%10
        n//=10
    return l1
def large2(n):
    a=largest(n)
    l2=0
    while(n>0):
        if(a>n%10 and n%10>l2):
            l2=n%10
        n=n//10
    print(l2)
n=int(input("enter the number :"))
large2(n)
        
