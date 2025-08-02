#Write a Program to Find out all Evil numbers present within a given range. 
def dectobin(n):
    a=1
    s=0
    while(n>0):
        s=s+(n%2)*a
        a=10*a
        n=n//2
    return s
def evil(n):
    a=dectobin(n)
    c=0
    while(a>0):
        if(a%10==1):
            c+=1
        a=a//10
    if(c%2==0):
        return(n)
'''n47=int(input("enter the number to start from = "))
m47=int(input("enter the end number = "))
for i in range (n47,m47+1,1):
    evil(i)'''
def nth(n):
    c=0
    num=0
    while(c<n):
        num+=1
        if(evil(num)):
            print(num)
            c+=1
    return num
print(nth(10))


