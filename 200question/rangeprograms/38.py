#38. Write a program to find out all Automorphic numbers present within a given range. 
def count(n):
    c=0
    while(n>0):
        n//=10
        c+=1
    return c
def automorphic(n):
    c=count(n)
    if((n**2)%(10**c)==n):
        print(n)
n38=int(input("enter the number to start from = "))
m38=int(input("enter the end number = "))
for i in range (n38,m38+1,1):
    automorphic(i)