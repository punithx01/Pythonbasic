#Write a program to find out how many 1 and 0 in a given number.
def binary(n):
    o=0
    a=1
    while(n>0):
        o=(n%2)*a+o
        a=a*10
        n=n//2
    print(o)
    return(o)
def count(n):
    c1=0
    c0=0
    a=binary(n)
    a1=a
    while(a>0):
        if((a%10)==1):
            c1+=1
        else:
            c0+=1
        a=a//10
    print("1's in ",n," :",c1,"\n0's in",n," :",c0)
n=int(input("enter the number :"))
count(n)
