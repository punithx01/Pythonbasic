# Write a Program to Find out all Trimorphic numbers present within a given range.
def digit(n):
    c=0
    while(n>0):
        n//=10
        c+=1
    return c
def trimorphic(n):
    if((n**3)%10**digit(n)==n):
        print(n)
n46=int(input("enter the number to start from = "))
m46=int(input("enter the end number = "))
for i in range (n46,m46+1,1):
    trimorphic(i)
